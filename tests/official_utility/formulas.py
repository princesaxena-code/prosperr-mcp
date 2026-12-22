"""A small evaluator for the Excel formulas used in the utility."""
import io
import re
import xml.etree.ElementTree as ET
import zipfile
from decimal import Decimal as D

from .functions import FUNCTIONS, ExcelError, compared, criterion, first, number, text

MAIN = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
RELATION = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
SKIPPED_SHEETS = {"BankCode", "IFSC", "SUMMARY", "Help"}
TOKEN = re.compile(r"""\s*(?:(?P<text>"(?:[^"]|"")*")|(?P<number>\d+\.?\d*|\.\d+)|(?P<op><>|<=|>=|[-+*/&=<>(),:!%{}])"""
                   r"""|(?P<sheet>'[^']+')|(?P<word>[$A-Za-z_][\w.$]*))\s*""")
CELL = re.compile(r"^\$?([A-Z]{1,3})\$?(\d+)$")
SHIFTABLE = re.compile(r'"[^"]*"|(?<![\w.$])(\$?)([A-Z]{1,3})(\$?)(\d+)(?![\w.(])')


def column_number(letters: str) -> int:
    n = 0
    for ch in letters:
        n = n * 26 + ord(ch) - 64
    return n


def column_name(n: int) -> str:
    out = ""
    while n:
        n, r = divmod(n - 1, 26)
        out = chr(65 + r) + out
    return out


def shifted(formula: str, columns: int, rows: int) -> str:
    """A formula shared from another cell, moved to where it is used."""
    def move(m):
        if m[2] is None:
            return m[0]
        column = m[2] if m[1] else column_name(column_number(m[2]) + columns)
        return f"{m[1]}{column}{m[3]}{m[4] if m[3] else int(m[4]) + rows}"
    return SHIFTABLE.sub(move, formula)


class Parser:
    """Formula text to nested tuples."""

    def __init__(self, text: str, sheet: str):
        self.sheet, self.at, self.tokens, i = sheet, 0, [], 0
        while i < len(text):
            m = TOKEN.match(text, i)
            if not m:
                raise SyntaxError(text[i:i + 30])
            self.tokens.append((m.lastgroup, m[m.lastgroup]))
            i = m.end()
        self.tokens.append(("end", ""))

    def next_is(self, *ops) -> bool:
        kind, value = self.tokens[self.at]
        return kind == "op" and value in ops

    def take(self):
        self.at += 1
        return self.tokens[self.at - 1]

    def expect(self, op):
        if not self.next_is(op):
            raise SyntaxError(f"expected {op}, found {self.tokens[self.at]}")
        self.at += 1

    def _chain(self, ops, below):
        left = below()
        while self.next_is(*ops):
            left = ("binary", self.take()[1], left, below())
        return left

    def expression(self): return self._chain(("=", "<>", "<", ">", "<=", ">="), self._joined)
    def _joined(self): return self._chain(("&",), self._sum)
    def _sum(self): return self._chain(("+", "-"), self._product)
    def _product(self): return self._chain(("*", "/"), self._signed)

    def _signed(self):
        if self.next_is("-", "+"):
            return ("binary", self.take()[1], ("value", D(0)), self._signed())
        node = self._atom()
        while self.next_is("%"):
            self.take()
            node = ("binary", "/", node, ("value", D(100)))
        return node

    def _atom(self):
        kind, value = self.take()
        if kind == "number":
            return ("value", D(value))
        if kind == "text":
            return ("value", value[1:-1].replace('""', '"'))
        if value == "(":
            inner = self.expression()
            self.expect(")")
            return inner
        if value == "{":
            items = [self.expression()]
            while self.next_is(","):
                self.take()
                items.append(self.expression())
            self.expect("}")
            return ("list", items)
        if kind == "sheet":
            self.expect("!")
            return self._range(value[1:-1], self.take()[1])
        if kind != "word":
            raise SyntaxError(f"unexpected {value}")
        if self.next_is("("):
            self.take()
            args = []
            while not self.next_is(")"):
                args.append(("value", None) if self.next_is(",") else self.expression())
                if self.next_is(","):
                    self.take()
            self.expect(")")
            return ("call", value.upper().replace("_XLFN.", ""), args)
        if self.next_is("!"):
            self.take()
            return self._range(value, self.take()[1])
        if CELL.match(value):
            return self._range(self.sheet, value)
        if value.upper() in ("TRUE", "FALSE"):
            return ("value", value.upper() == "TRUE")
        if self.next_is(":"):
            self.take()
            return ("between", value.lower(), self.take()[1].lower())
        return ("name", value.lower())

    def _range(self, sheet, first):
        m = CELL.match(first)
        start = end = (m[1], int(m[2]))
        if self.next_is(":"):
            self.take()
            m = CELL.match(self.take()[1])
            end = (m[1], int(m[2]))
        return ("range", sheet, start, end)


class Workbook:
    """Formulas, fixed values and defined names of the utility, read straight from its zip file."""

    def __init__(self, path):
        with zipfile.ZipFile(path) as outer:
            inner = next(n for n in outer.namelist() if n.lower().endswith(".xlsm"))
            book = zipfile.ZipFile(io.BytesIO(outer.read(inner)))

        def root(name):
            return ET.fromstring(book.read(name))
        workbook = root("xl/workbook.xml")
        strings = ["".join(t.text or "" for t in item.iter(MAIN + "t")) for item in root("xl/sharedStrings.xml")]
        files = {r.get("Id"): r.get("Target") for r in root("xl/_rels/workbook.xml.rels")}
        self.names, self.formulas, self.values, self._parsed = {}, {}, {}, {}
        for d in workbook.iter(MAIN + "definedName"):
            if d.text and "#REF" not in d.text:
                if d.get("localSheetId") is None or d.get("name").lower() not in self.names:
                    self.names[d.get("name").lower()] = d.text
        for sheet in workbook.iter(MAIN + "sheet"):
            if sheet.get("name") not in SKIPPED_SHEETS:
                self._read_sheet(sheet.get("name"), root("xl/" + files[sheet.get(RELATION)]), strings)

    def _read_sheet(self, sheet, xml, strings):
        shared = {}
        for c in xml.iter(MAIN + "c"):
            f, v, m = c.find(MAIN + "f"), c.find(MAIN + "v"), CELL.match(c.get("r"))
            key = (sheet, m[1], int(m[2]))
            if f is not None:
                if f.text and f.get("t") == "shared":
                    shared[f.get("si")] = (f.text, column_number(m[1]), key[2])
                if f.text:
                    self.formulas[key] = f.text
                else:
                    text, column, row = shared[f.get("si")]
                    self.formulas[key] = shifted(text, column_number(m[1]) - column, key[2] - row)
            elif v is not None and v.text is not None:
                kind = c.get("t")
                self.values[key] = strings[int(v.text)] if kind == "s" else v.text if kind else D(v.text)

    def parsed(self, key):
        if key not in self._parsed:
            text, sheet = (self.names[key], "") if isinstance(key, str) else (self.formulas[key], key[0])
            self._parsed[key] = Parser(text, sheet).expression()
        return self._parsed[key]

    def address(self, name: str) -> tuple:
        """Cell for a defined name (its first cell) or for "Sheet!A1"."""
        sheet, cell = self.names.get(name.lower(), name).rsplit("!", 1)
        m = CELL.match(cell.split(":")[0])
        return sheet.strip("'"), m[1], int(m[2])


class Sheet:
    """The utility with some cells filled in. An input may be a value or a function of the sheet. `macros` stands in for
    functions that are in the utility's locked macros."""

    def __init__(self, book: Workbook, inputs: dict, macros: dict | None = None):
        self.book, self.functions = book, FUNCTIONS | (macros or {})
        self.cells = {book.address(k): D(v) if type(v) is int else v for k, v in inputs.items()}

    def __getitem__(self, name: str):
        return self._cell(self.book.address(name))

    def _cell(self, key):
        if key not in self.cells:
            if key not in self.book.formulas:
                return self.book.values.get(key)
            self.cells[key] = first(self._evaluate(self.book.parsed(key)))
        elif callable(self.cells[key]):
            self.cells[key] = self.cells[key](self)
        return self.cells[key]

    def _evaluate(self, node):
        kind = node[0]
        if kind == "value":
            return node[1]
        if kind == "range":
            _, sheet, (left, top), (right, bottom) = node
            cells = [self._cell((sheet, column_name(c), r)) for r in range(top, bottom + 1)
                     for c in range(column_number(left), column_number(right) + 1)]
            return cells if len(cells) > 1 else cells[0]
        if kind in ("name", "between"):
            return self._evaluate(self._block(node))
        if kind == "list":
            return [self._evaluate(item) for item in node[1]]
        if kind == "binary":
            _, op, a, b = node
            a, b = self._evaluate(a), self._evaluate(b)
            if op == "&":
                return text(a) + text(b)
            if op not in "+-*/":
                return compared(op, a, b)
            a, b = number(a), number(b)
            return a + b if op == "+" else a - b if op == "-" else a * b if op == "*" else a / b
        _, name, args = node
        if name == "IF":
            chosen = 1 if number(self._evaluate(args[0])) else 2
            return self._evaluate(args[chosen]) if chosen < len(args) else False
        if name in ("ISERROR", "IFERROR"):
            try:
                value = self._evaluate(args[0])
            except (ExcelError, ArithmeticError):
                return True if name == "ISERROR" else self._evaluate(args[1])
            return False if name == "ISERROR" else value
        if name in ("COUNTIF", "COUNTIFS"):
            return D(len(self._matching(args)))
        if name == "SUMIF":
            return self._total(args[2] if len(args) > 2 else args[0], self._matching(args[:2]))
        if name == "SUMIFS":  # a list as the last criterion means any of its values
            options = args[-1][1] if args[-1][0] == "list" else args[-1:]
            return sum(self._total(args[0], self._matching([*args[1:-1], option])) for option in options)
        if name == "VLOOKUP":
            return self._looked_up(*args)
        return self.functions[name](*map(self._evaluate, args))

    def _block(self, node):
        """The range behind a name, or from one name to another."""
        if node[0] == "name":
            return self._block(self.book.parsed(node[1]))
        if node[0] == "between":
            _, sheet, *corners = self._block(("name", node[1])) + self._block(("name", node[2]))[2:]
            columns, rows = [column_number(c) for c, _ in corners], [r for _, r in corners]
            return ("range", sheet, (column_name(min(columns)), min(rows)), (column_name(max(columns)), max(rows)))
        return node

    def _offset(self, node, row: int, column: int):
        """The cell `row` down and `column` right of the first cell of a range."""
        _, sheet, (left, top), _ = self._block(node)
        return self._cell((sheet, column_name(column_number(left) + column), top + row))

    def _matching(self, pairs) -> list[tuple[int, int]]:
        """Positions where every (range, criterion) pair holds. A cell in error matches nothing."""
        def holds(node, test, r, c):
            try:
                return test(self._offset(node, r, c))
            except (ExcelError, ArithmeticError):
                return False
        _, _, (left, top), (right, bottom) = self._block(pairs[0])
        tests = [(pairs[i], criterion(self._evaluate(pairs[i + 1]))) for i in range(0, len(pairs), 2)]
        return [(r, c) for r in range(bottom - top + 1) for c in range(column_number(right) - column_number(left) + 1)
                if all(holds(node, test, r, c) for node, test in tests)]

    def _total(self, node, positions) -> D:
        cells = [first(self._offset(node, *p)) for p in positions]
        return sum((x for x in cells if isinstance(x, D)), D(0))

    def _looked_up(self, wanted, table, column, exact=("value", True)):
        wanted, column = first(self._evaluate(wanted)), int(number(self._evaluate(column))) - 1
        _, _, (_, top), (_, bottom) = self._block(table)
        nearest = exact == ("value", True) or bool(number(self._evaluate(exact)))
        found = None
        for r in range(bottom - top + 1):
            cell = self._offset(table, r, 0)
            if cell is not None and (compared("=", cell, wanted) or nearest and compared("<=", cell, wanted)):
                found = r
                if not nearest:
                    break
        if found is None or wanted is None:
            raise ExcelError("#N/A")
        return self._offset(table, found, column)
