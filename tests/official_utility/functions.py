"""Excel functions and value rules used by the utility's formulas."""
import re
from decimal import ROUND_HALF_UP, ROUND_UP, Decimal as D


class ExcelError(Exception):
    """#VALUE!, #NAME? and similar."""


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


def position(wanted: str, s: str) -> D:
    at = s.lower().find(wanted.lower())
    if at < 0:
        raise ExcelError("#VALUE!")
    return D(at + 1)


def criterion(wanted):
    """Test of a cell for COUNTIF and SUMIF: "=56", ">5", "*Dividend*" or a plain value."""
    op, rest = re.match(r"(<>|<=|>=|=|<|>)?(.*)", text(wanted), re.S).groups()
    if op in (None, "=", "<>"):
        pattern = re.compile(".*".join(map(re.escape, rest.split("*"))), re.I | re.S)
        return lambda cell: bool(pattern.fullmatch(text(cell))) != (op == "<>")
    return lambda cell: isinstance(first(cell), D) and compared(op, cell, number(rest))


FUNCTIONS = {
    "SUM": lambda *a: sum(numbers(a), D(0)),
    "MIN": lambda *a: min(numbers(a), default=D(0)),
    "MAX": lambda *a: max(numbers(a), default=D(0)),
    "ROUND": lambda x, n: rounded(number(x), number(n)),
    "ABS": lambda x: abs(number(x)),
    "INT": lambda x: number(x).to_integral_value("ROUND_FLOOR"),
    "TRUNC": lambda x, n=D(0): number(x).to_integral_value("ROUND_DOWN"),
    "FLOOR": lambda x, unit: number(x) // number(unit) * number(unit),
    "ROUNDUP": lambda x, n: number(x).quantize(D(1).scaleb(-int(number(n))), rounding=ROUND_UP),
    "VALUE": number,
    "NOT": lambda x: not number(x),
    "AND": lambda *a: all(number(x) for x in a),
    "OR": lambda *a: any(number(x) for x in a),
    "LEFT": lambda s, n=D(1): text(s)[:int(number(n))],
    "RIGHT": lambda s, n=D(1): text(s)[-int(number(n)):],
    "ISBLANK": lambda x: first(x) is None,
    "MID": lambda s, start, n: text(s)[int(number(start)) - 1:][:int(number(n))],
    "TRIM": lambda s: " ".join(text(s).split()),
    "UPPER": lambda s: text(s).upper(),
    "SEARCH": lambda wanted, s: position(text(wanted), text(s)),
    "CONCAT": lambda *a: "".join(map(text, a)),
    "CONCATENATE": lambda *a: "".join(map(text, a)),
    "ISDROPDOWNBLANK": lambda x: text(x) in ("", "(Select)"),  # one of the utility's own macros
    "SINGLE": first,
}
