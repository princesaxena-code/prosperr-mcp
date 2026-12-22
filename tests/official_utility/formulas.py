"""A small evaluator for the Excel formulas used in the utility."""
import io
import re
import xml.etree.ElementTree as ET
import zipfile
from decimal import ROUND_HALF_UP, Decimal as D

MAIN = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
RELATION = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
SKIPPED_SHEETS = {"BankCode", "IFSC", "SUMMARY", "Help"}
TOKEN = re.compile(r"""\s*(?:(?P<text>"(?:[^"]|"")*")|(?P<number>\d+\.?\d*|\.\d+)|(?P<op><>|<=|>=|[-+*/&=<>(),:!])"""
                   r"""|(?P<sheet>'[^']+')|(?P<word>[$A-Za-z_][\w.$]*))\s*""")
CELL = re.compile(r"^\$?([A-Z]{1,3})\$?(\d+)$")
SHIFTABLE = re.compile(r'"[^"]*"|(?<![\w.$])(\$?)([A-Z]{1,3})(\$?)(\d+)(?![\w.(])')


class ExcelError(Exception):
    """#VALUE!, #NAME? and similar."""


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
        return self._atom()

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


def first(v):
    return (v[0] if v else None) if isinstance(v, list) else v


def number(v) -> D:
    v = first(v)
    if v is None:
        return D(0)
    if isinstance(v, str):
        try:
            return D(v.strip())
        except ArithmeticError:
            raise ExcelError("#VALUE!") from None
    return D(int(v)) if isinstance(v, bool) else D(v)


def text(v) -> str:
    v = first(v)
    return "" if v is None else format(v.normalize(), "f") if isinstance(v, D) else str(v)


def numbers(args) -> list[D]:
    """Arguments of SUM, MIN and MAX: text and blanks inside a range are ignored."""
    out = []
    for a in args:
        out += [x for x in a if isinstance(x, D)] if isinstance(a, list) else [number(a)]
    return out


def rounded(x: D, places: D) -> D:
    unit = D(1).scaleb(-int(places))
    return (x / unit).quantize(D(1), rounding=ROUND_HALF_UP) * unit


def compared(op, a, b) -> bool:
    a, b = first(a), first(b)
    a = ("" if isinstance(b, str) else D(0)) if a is None else a
    b = ("" if isinstance(a, str) else D(0)) if b is None else b
    if isinstance(a, str) != isinstance(b, str):
        a, b = int(isinstance(a, str)), int(isinstance(b, str))  # Excel ranks text above numbers
    elif isinstance(a, str):
        a, b = a.lower(), b.lower()
    return {"=": a == b, "<>": a != b, "<": a < b, ">": a > b, "<=": a <= b, ">=": a >= b}[op]


FUNCTIONS = {
    "SUM": lambda *a: sum(numbers(a), D(0)),
    "MIN": lambda *a: min(numbers(a), default=D(0)),
    "MAX": lambda *a: max(numbers(a), default=D(0)),
    "ROUND": lambda x, n: rounded(number(x), number(n)),
    "ABS": lambda x: abs(number(x)),
    "INT": lambda x: number(x).to_integral_value("ROUND_FLOOR"),
    "VALUE": number,
    "AND": lambda *a: all(number(x) for x in a),
    "OR": lambda *a: any(number(x) for x in a),
    "MID": lambda s, start, n: text(s)[int(number(start)) - 1:][:int(number(n))],
    "SINGLE": first,
}


class Sheet:
    """The utility with some cells filled in. An input may be a value or a function of the sheet."""

    def __init__(self, book: Workbook, inputs: dict):
        self.book = book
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
        if kind == "name":
            return self._evaluate(self.book.parsed(node[1]))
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
        if name == "ISERROR":
            try:
                self._evaluate(args[0])
            except ExcelError:
                return True
            return False
        if name in ("COUNTIF", "SUMIF"):
            return self._matching(name, args)
        return FUNCTIONS[name](*map(self._evaluate, args))

    def _matching(self, name, args):
        """COUNTIF, and SUMIF over a block of the same shape starting at the first cell of the sum range."""
        def block(node):
            return self.book.parsed(node[1]) if node[0] == "name" else node
        _, sheet, (left, top), (right, bottom) = block(args[0])
        wanted, total = text(self._evaluate(args[1])).lower(), D(0)
        for r in range(top, bottom + 1):
            for c in range(column_number(left), column_number(right) + 1):
                if text(self._cell((sheet, column_name(c), r))).lower() == wanted:
                    if name == "COUNTIF":
                        total += 1
                    else:
                        _, sums, (s_left, s_top), _ = block(args[2])
                        total += number(self._cell((sums, column_name(column_number(s_left) + c - column_number(left)), s_top + r - top)))
        return total
