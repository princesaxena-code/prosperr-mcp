"""The common shape both PDF readers produce, and how amounts and dates are recognised in it."""
import re
from datetime import date, datetime
from typing import NamedTuple

AMOUNT = re.compile(r"^\(?-?(?:₹|Rs\.?)?\s*-?(\d{1,3}(?:,\d{2,3})+|\d+)(\.\d{1,2})?\)?$")
MONEY_AT_END = re.compile(r"(-?(?:\d{1,3}(?:,\d{2,3})+|\d+)\.\d{2})(?=\s|$)")
DATE_FORMATS = ("%d-%b-%Y", "%d/%m/%Y", "%d-%m-%Y", "%Y-%m-%d", "%d.%m.%Y", "%d %b %Y", "%d-%B-%Y")


class Row(NamedTuple):
    page: int
    cells: list[str]

    @property
    def text(self) -> str:
        return " ".join(c for c in self.cells if c)


class Reading(NamedTuple):
    """What one reader saw. `rows` come from tables, `lines` from running text."""
    reader: str
    rows: list[Row]
    lines: list[Row]
    pages: int

    @property
    def text(self) -> str:
        return "\n".join(r.text for r in (*self.lines, *self.rows))


def clean(cell) -> str:
    """One line, with the odd dashes and spaces that PDF files use made plain."""
    text = str(cell or "").replace("\u00ad", "-")
    text = re.sub(r"[\u2010-\u2015\u2212]", "-", text)
    return re.sub(r"\s+", " ", text.replace("\u00a0", " ")).strip()


def amount(cell: str) -> int | None:
    """Whole rupees, or None if the cell is not an amount. 1,23,456.50 gives 123457."""
    text = cell.strip()
    if not AMOUNT.match(text):
        return None
    negative = "-" in text or text.startswith("(") and text.endswith(")")
    number = re.sub(r"[^\d.]", "", re.sub(r"Rs\.?", "", text))
    rupees, _, paise = number.partition(".")
    value = int(rupees) + (1 if paise and int(paise.ljust(2, "0")) >= 50 else 0)
    return -value if negative else value


def money(text: str) -> list[int]:
    """Figures with paise anywhere in a text."""
    return [v for x in MONEY_AT_END.findall(text) if (v := amount(x)) is not None]


def amounts(row: Row) -> list[int]:
    """Amounts in a row, left to right. A line of plain text counts only figures with paise, as section numbers have none."""
    if len(row.cells) == 1:
        return money(row.cells[0])
    return [v for c in row.cells if (v := amount(c)) is not None]


def day(cell: str) -> date | None:
    for f in DATE_FORMATS:
        try:
            return datetime.strptime(cell.strip(), f).date()
        except ValueError:
            continue
    return None
