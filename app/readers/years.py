"""The year a document is for. The new Act counts "tax years" from April 2026, so tax year 2026-27 is not assessment year 2026-27."""
import re

YEAR = r"(20\d\d)\s?-\s?(?:20)?(\d\d)\b"


def year_of(text: str) -> str | None:
    """`2026-27` for an assessment year, `tax year 2026-27` under the new Act, or None if the text does not say."""
    if y := _first(rf"\btax\s+year\b\D{{0,60}}?{YEAR}", text):
        return f"tax year {_named(y)}"
    for pair in re.finditer(rf"\b{YEAR}\s+{YEAR}", text):  # financial year, then assessment year, as in the 26AS text file
        first, second = int(pair[1]), int(pair[3])
        if second == first + 1 and _real(pair[1], pair[2]) and _real(pair[3], pair[4]):
            return _named(second)
    if y := _first(rf"assessment\s+year\D{{0,200}}?{YEAR}", text):
        return _named(y)
    if y := _first(rf"financial\s+year\D{{0,60}}?{YEAR}", text):
        return _named(y + 1)
    return None


def income_from(year: str) -> int:
    """The calendar year in whose April the income of this year starts."""
    start = int(re.search(r"20\d\d", year)[0])
    return start if year.startswith("tax year") else start - 1


def _first(pattern: str, text: str) -> int | None:
    match = re.search(pattern, text, re.I | re.S)
    return int(match[1]) if match and _real(match[1], match[2]) else None


def _real(start: str, end: str) -> bool:
    return (int(start) + 1) % 100 == int(end)


def _named(start: int) -> str:
    return f"{start}-{(start + 1) % 100:02d}"
