"""What every question shares: the shape of a question, and short ways to ask the engine."""
from collections.abc import Callable
from typing import NamedTuple

from prosperr.engine import compute_itr1, compute_itr2
from prosperr.itr2.models import Itr2Taxpayer
from prosperr.models import Taxpayer

PERSON = dict(date_of_birth="1990-06-15", filing_date="2026-07-20")
SOLD = "2025-08-01"
ORDINARY = "The person is a resident individual aged 35, taxed under section 115BAC(1A) (the new regime)."
OLD = "The person is a resident individual aged 35 who has opted out of section 115BAC(1A) (the old regime)."
RESIDENT = "The person is a resident individual aged 35."
REGIME = {"regime": "new (taxed under section 115BAC(1A)) or old (opted out of it in time)"}


class Rule(NamedTuple):
    id: str
    form: str
    name: str
    question: str
    inputs: dict[str, str]
    output: str
    run: Callable[..., object]
    ours: str


def itr1(regime: str, **facts) -> dict:
    return compute_itr1(Taxpayer(**PERSON | facts))[f"{regime}_regime"]


def itr2(regime: str, **facts) -> dict:
    return compute_itr2(Itr2Taxpayer(**PERSON | facts))[f"{regime}_regime"]


def interest(amount: int) -> dict:
    return {"other_sources": {"other": amount}}


def born(age: int) -> str:
    """A date of birth that makes the person this old at the end of the year."""
    return f"{2025 - age}-06-15"


def sale(kind: str, price: int, **facts) -> dict:
    """A sale at `price`, by default of something without cost, held for long."""
    return dict(kind=kind, sale_price=price, cost=0, bought_on="2015-05-01", sold_on=SOLD) | facts
