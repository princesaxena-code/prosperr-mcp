"""The taxpayer and result under review, with what the checks need to know about them."""
import hashlib
import json
import re
from datetime import date
from typing import NamedTuple

from pydantic import BaseModel

from ..common import RULES, to_date
from ..itr2.models import Itr2Taxpayer
from ..itr3.models import Itr3Taxpayer
from ..itr4_models import Itr4Taxpayer
from ..models import CommonFacts, RevisedReturn, SpecialReturn, UpdatedReturn
from ..years import FIRST

DETAILS = {RevisedReturn: "revised.", SpecialReturn: "special.", UpdatedReturn: "updated."}  # where their fields are in the input


class Ask(NamedTuple):
    id: str  # with a mark added, it goes into `confirmed` once the user says "none" or "correct as entered"
    ask: str  # can be put to the user as it is
    why: str
    fields: list[str]  # where the answer goes; entries are counted from 1. An empty list stands for the whole input


class Case:
    def __init__(self, t: CommonFacts, result: dict, details=None):
        self.t, self.result, self.details = t, result, details
        found = (result.get(k) for k in ("new_regime", "old_regime", "computation"))
        self.regimes = [r for r in found if r and "total_income" in r]
        self.usable = [r for r in self.regimes if r["usable"] and "net_tax" in r]
        self.is_itr2 = isinstance(t, Itr2Taxpayer)
        self.is_itr3, self.is_itr4 = isinstance(t, Itr3Taxpayer), isinstance(t, Itr4Taxpayer)  # an ITR-3 is an ITR-2 with a business
        self.is_family = (self.is_itr2 or self.is_itr4) and t.status != "individual"  # or, in ITR-4, a firm
        self.due = to_date(next((r["due_date"] for r in self.regimes if "due_date" in r), RULES["due_date"]))

    def mark(self, fields: list[str]) -> str:
        """Six characters that change when any of these figures does. A field of one entry in a list stands for the whole entry.
        The first year is left out, so that approvals given before there was a choice of year still hold."""
        about = [self._value(f) for f in fields] if fields else [_plain(self.t, {"confirmed", *([] if self.t.income_year != FIRST else ["income_year"])}), _plain(self.details)]
        return hashlib.sha256(json.dumps(about, default=str, sort_keys=True).encode()).hexdigest()[:6]

    def _value(self, field: str):
        if entry := re.match(r"(\w+)\[(\d+)\]", field):
            return _plain(getattr(self.t, entry[1])[int(entry[2]) - 1])
        first, *rest = field.split(".")
        value = self.details if first in ("revised", "special", "updated") else getattr(self.t, first)
        for name in rest:
            value = getattr(value, name)
        return _plain(value)

    @property
    def filing(self) -> tuple[str, date]:
        """The input field and the date of the return being computed."""
        return f"{DETAILS.get(type(self.details), '')}filing_date", (self.details or self.t).filing_date

    @property
    def old_matters(self) -> bool:
        """The old regime can be used, and the new one does not already bring the tax to nil."""
        return any(r["regime"] == "old" for r in self.usable) and all(r["net_tax"] for r in self.usable if r["regime"] == "new")

    @property
    def best(self) -> dict | None:
        """The usable regime with the lower tax."""
        return min(self.usable, key=lambda r: r["net_tax"], default=None)


def today() -> date:
    return date.today()


def _plain(value, leave_out=None):
    if isinstance(value, BaseModel):
        return value.model_dump(mode="json", exclude=leave_out)
    return [_plain(v) for v in value] if isinstance(value, list) else value


def not_given(model, *names: str) -> list[str]:
    """Those of the fields that are missing from the input. One that was left out by default is not in the input."""
    return [name for name in names if name not in model.model_fields_set]


def rupees(amount: int) -> str:
    """Rs 12,34,567: Indian grouping."""
    text, last = str(amount), 3
    if len(text) <= last:
        return f"Rs {text}"
    head, tail = text[:-last], text[-last:]
    pairs = []
    while head:
        pairs.insert(0, head[-2:])
        head = head[:-2]
    return f"Rs {','.join(pairs)},{tail}"
