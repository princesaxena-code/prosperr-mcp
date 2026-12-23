"""Sales of listed shares and equity funds in the AIS. Rows of one day and term are added up; a share held since before February 2018
stays alone, as its value of that time is compared share by share, s.55(2)(ac)."""
import re
from decimal import ROUND_HALF_UP, Decimal
from typing import NamedTuple

from ..reading.rows import Row, amount, day
from .found import Check, Found

SALE = re.compile(r"^SFT-(17|18|017|018)(?!.*PUR)", re.I)
COLUMNS = {"date": "DATEOFSALE", "name": "SECURITYNAME", "class": "SECURITYCLASS", "term": "ASSETTYPE", "price": "SALESCONSIDERATION", "cost": "COSTOFACQ",
           "value_2018": "FAIRMARKETVALUE", "status": "STATUS"}
EQUITY = re.compile(r"listed equity share|equity oriented|business trust", re.I)
FIELDS = ("sale_price", "sale_cost", "sale_value_2018")


class Group(NamedTuple):
    label: str
    row: Row
    amounts: dict[str, Decimal]


def _exact(cell: str) -> Decimal:
    return Decimal(re.sub(r"[^\d.]", "", cell) or 0) if amount(cell) is not None else Decimal(0)


def _rupees(value: Decimal) -> int:
    return int(value.quantize(Decimal(1), ROUND_HALF_UP))


class Sales:
    def __init__(self) -> None:
        self.code, self.stated, self.rows, self.added = "", 0, 0, Decimal(0)
        self.columns: dict[str, int] | None = None
        self.groups: dict[str, Group] = {}
        self.checks: list[Check] = []

    def section(self, code: str, stated: int) -> None:
        """A new summary row. `code` ends in (M) for a sale on the market."""
        self.finish()
        self.code, self.stated = (code if SALE.match(code) else ""), stated

    def finish(self) -> None:
        if self.code and self.rows:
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
        if not self.columns or max(self.columns.values()) >= len(row.cells):
            return False
        cell = {name: row.cells[i] for name, i in self.columns.items()}
        cell["status"] = next((c for c in row.cells[self.columns["status"]:] if c), "")  # the last column can come out split in two
        when, term = day(cell["date"]), re.search(r"long|short", cell["term"], re.I)
        if cell["status"].lower() != "active" or not when or amount(cell["price"]) is None:
            return False
        self.rows, self.added = self.rows + 1, self.added + _exact(cell["price"])
        if not term or not EQUITY.search(cell["class"]) or not self.code.endswith("(M)"):
            return True  # counted in the sum, and left to the user
        term = term[0].lower()
        value_2018 = _exact(cell["value_2018"]) if term == "long" else Decimal(0)
        key, label = f"{self.code} {when.isoformat()} {term}", f"Sold {when:%d %b %Y}, {term} term"
        if value_2018:
            key, label = f"{key} {self.rows}", f"{label}, {re.sub(r'[(].*', '', cell['name']).strip()[:40]}"
        old = self.groups.get(key)
        amounts = {"sale_price": _exact(cell["price"]), "sale_cost": _exact(cell["cost"]), "sale_value_2018": value_2018}
        self.groups[key] = Group(label, old.row if old else row, {k: v + (old.amounts[k] if old else 0) for k, v in amounts.items()})
        return True

    def found(self) -> list[Found]:
        out = []
        for key, g in self.groups.items():
            for field, name in zip(FIELDS, ("price", "cost", "value on 31 Jan 2018")):
                value = _rupees(g.amounts[field])
                if value or field != "sale_value_2018":
                    out.append(Found(field, f"{g.label}: {name}", value, g.row.page, g.row.text, key, note="The AIS gives no cost for this sale" if field == "sale_cost" and not value else ""))
        return out
