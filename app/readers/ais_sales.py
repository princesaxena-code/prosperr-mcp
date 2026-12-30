"""Sales of listed shares and equity funds in the AIS. Rows of one day and term are added up; a share held since before February 2018
stays alone, as its value of that time is compared share by share, s.55(2)(ac).

A sale is read from the words of its row, as a reader can join or split cells: it ends with the term, the quantity, the price of one, the
price, the tax on it (funds only), the cost, the two values of 2018, the indexed cost and the status. Quantity times the price of one
must give the price. Other layouts are read by their column names."""
import re
from datetime import date
from decimal import ROUND_HALF_UP, Decimal
from typing import NamedTuple

from ..reading.rows import Row, amount, day
from .found import Check, Found

SALE = re.compile(r"^SFT-(17|18|017|018)(?!.*PUR)", re.I)
COLUMNS = {"date": "DATEOFSALE", "name": "SECURITYNAME", "class": "SECURITYCLASS", "term": "ASSETTYPE", "price": "SALESCONSIDERATION", "cost": "COSTOFACQ",
           "value_2018": "FAIRMARKETVALUE", "status": "STATUS"}
EQUITY = re.compile(r"\blisted equity share|equity oriented|business trust", re.I)
NOT_EQUITY = re.compile(r"\bother units?\b", re.I)
WORDS = re.compile(r"^(?:(?P<serial>\d{1,5}) )?(?P<before>.*?)(?P<date>\d{2}/\d{2}/\d{4})(?P<about>.*)\b(?P<term>long|short)(?: term)?"
                   r"(?P<numbers>(?:(?: [A-Z]+)* \d[\d,]*(?:\.\d+)?){7,8}) (?P<status>active|inactive)$", re.I)
FILLER = re.compile(r"\b(unit of equity oriented mutual fund|listed equity share|market|AMC \((redemption|purchase) ?\))", re.I)
FIELDS = ("sale_price", "sale_cost", "sale_value_2018")


class Group(NamedTuple):
    label: str
    row: Row
    amounts: dict[str, Decimal]


def _exact(cell: str) -> Decimal:
    return Decimal(re.sub(r"[^\d.]", "", cell) or 0) if amount(cell) is not None else Decimal(0)


def _rupees(value: Decimal) -> int:
    return int(value.quantize(Decimal(1), ROUND_HALF_UP))


class Sale(NamedTuple):
    serial: str
    when: date
    term: str | None
    equity: bool
    name: str
    price: Decimal
    cost: Decimal
    value_2018: Decimal
    active: bool


def _by_words(row: Row, fund_house: bool) -> Sale | None:
    match = WORDS.match(row.text)
    when = day(match["date"]) if match else None
    if not when:
        return None
    numbers = [Decimal(x.replace(",", "")) for x in match["numbers"].split() if x[0].isdigit()]  # a word of the headings can end up between them
    if len(numbers) != 7 + fund_house:  # only a sale back to the fund house shows the tax on it
        return None
    quantity, each, price, cost, value_2018 = *numbers[:3], numbers[-4], numbers[-2]
    if abs(quantity * each - price) > 1 + (quantity + each) / 200:  # both are rounded to paise
        return None
    about = match["about"]
    equity = bool(EQUITY.search(about)) and not NOT_EQUITY.search(about)
    return Sale(match["serial"] or "", when, match["term"].lower(), equity, FILLER.sub("", about), price, cost, value_2018, match["status"].lower() == "active")


class Sales:
    def __init__(self) -> None:
        self.code, self.rows, self.added, self.number = "", 0, Decimal(0), ""
        self.stated: int | None = None
        self.columns: dict[str, int] | None = None
        self.groups: dict[str, Group] = {}
        self.checks: list[Check] = []

    def section(self, code: str, stated: int | None, number: str = "") -> None:
        """A new summary row, with its printed number. `code` ends in (M) for a sale on the market. `stated` is None if the amount was lost."""
        self.finish()
        self.number = number
        self.code, self.stated = (code if SALE.match(code) else ""), stated

    def finish(self) -> None:
        if self.code and self.rows and self.stated is not None:
            self.checks.append(Check("Sales of the section add up", abs(self.added - self.stated) <= max(2, self.rows // 2), FIELDS, self.code))
        self.code, self.columns, self.rows, self.added = "", None, 0, Decimal(0)

    def heading(self, row: Row) -> bool:
        heads = [re.sub(r"\s", "", c).upper() for c in row.cells]
        at = {name: next((i for i, h in enumerate(heads) if h.startswith(word)), None) for name, word in COLUMNS.items()}
        if at["name"] is None and at["date"] is not None:
            at["name"] = at["date"] + 1  # the two headings can come out in one cell; the rows below stay apart
        if not self.code or None in at.values():
            return False
        self.columns = at
        return True

    def add(self, row: Row) -> bool:
        sale = (_by_words(row, "18" in self.code[:7]) or self._by_columns(row)) if self.code else None
        if not sale:
            return False
        if not sale.active:
            return True
        self.rows, self.added = self.rows + 1, self.added + sale.price
        if not sale.term or not sale.equity or not self.code.endswith("(M)"):
            return True  # counted in the sum, and left to the user
        value_2018 = sale.value_2018 if sale.term == "long" else Decimal(0)
        key, label = f"{self.code} {sale.when.isoformat()} {sale.term}", f"Sold {sale.when:%d %b %Y}, {sale.term} term"
        if value_2018:  # the printed number of the sale: a count would shift if one reader missed a row
            key, label = f"{key} {sale.serial or self.rows}", f"{label}, {re.sub(r'[(].*', '', sale.name).strip()[:40]}"
            if key in self.groups:  # the same number in another section of this code
                key = f"{key}/{self.number}"
        old = self.groups.get(key)
        amounts = {"sale_price": sale.price, "sale_cost": sale.cost, "sale_value_2018": value_2018}
        self.groups[key] = Group(label, old.row if old else row, {k: v + (old.amounts[k] if old else 0) for k, v in amounts.items()})
        return True

    def _by_columns(self, row: Row) -> Sale | None:
        if not self.columns or max(self.columns.values()) >= len(row.cells):
            return None
        cell = {name: row.cells[i] for name, i in self.columns.items()}
        status = next((c for c in row.cells[self.columns["status"]:] if c), "").lower()  # the last column can come out split in two
        when, term = day(cell["date"]), re.search(r"long|short", cell["term"], re.I)
        if status not in ("active", "inactive") or not when or amount(cell["price"]) is None:
            return None
        return Sale(row.cells[0] if row.cells[0].isdigit() else "", when, term[0].lower() if term else None, bool(EQUITY.search(cell["class"])), cell["name"],
                    _exact(cell["price"]), _exact(cell["cost"]), _exact(cell["value_2018"]), status == "active")

    def found(self) -> list[Found]:
        out = []
        for key, g in self.groups.items():
            for field, name in zip(FIELDS, ("price", "cost", "value on 31 Jan 2018")):
                value = _rupees(g.amounts[field])
                if value or field != "sale_value_2018":
                    out.append(Found(field, f"{g.label}: {name}", value, g.row.page, g.row.text, key, note="The AIS gives no cost for this sale" if field == "sale_cost" and not value else ""))
        return out
