"""The taxpayer and result under review, with what the checks need to know about them."""
from typing import NamedTuple

from ..itr2.models import Itr2Taxpayer
from ..models import CommonFacts


class Ask(NamedTuple):
    id: str  # goes into `confirmed` once the user says "none" or "correct as entered"
    ask: str  # can be put to the user as it is
    why: str
    fields: list[str]  # where the answer goes


class Case:
    def __init__(self, t: CommonFacts, result: dict, details=None):
        self.t, self.result, self.details = t, result, details
        found = (result.get(k) for k in ("new_regime", "old_regime", "computation"))
        self.regimes = [r for r in found if r and "total_income" in r]
        self.usable = [r for r in self.regimes if r["usable"] and "net_tax" in r]
        self.is_itr2 = isinstance(t, Itr2Taxpayer)
        self.is_family = self.is_itr2 and t.status == "huf"

    @property
    def old_matters(self) -> bool:
        """The old regime can be used, and the new one does not already bring the tax to nil."""
        return any(r["regime"] == "old" for r in self.usable) and all(r["net_tax"] for r in self.usable if r["regime"] == "new")

    @property
    def best(self) -> dict | None:
        """The usable regime with the lower tax."""
        return min(self.usable, key=lambda r: r["net_tax"], default=None)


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
