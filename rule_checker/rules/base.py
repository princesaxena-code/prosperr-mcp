"""What every question shares: the shape of a question, and short ways to ask the engine.

Dates that belong to a question are `Fixed`, written for the income of 2025-26. In a later year they move on with it."""
from collections.abc import Callable
from typing import NamedTuple

from prosperr.engine import compute_itr1, compute_itr2
from prosperr.itr2.models import Itr2Taxpayer
from prosperr.models import Taxpayer
from prosperr.years import FIRST, current_year


class Fixed(str):
    """A date of the question, not of the case."""


PERSON = dict(date_of_birth=Fixed("1990-06-15"), filing_date=Fixed("2026-07-20"))
SOLD = Fixed("2025-08-01")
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


def years_on() -> int:
    """How many years the year being checked lies after 2025-26."""
    return int(current_year()[:4]) - int(FIRST[:4])


def in_this_year(x):
    """`x` with its fixed dates moved to the year being checked."""
    if isinstance(x, dict):
        return {k: in_this_year(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [in_this_year(v) for v in x]
    return f"{int(x[:4]) + years_on()}{x[4:]}" if isinstance(x, Fixed) else x


def person(**facts) -> Taxpayer:
    return Taxpayer(income_year=current_year(), **in_this_year(PERSON | facts))


def person2(**facts) -> Itr2Taxpayer:
    return Itr2Taxpayer(income_year=current_year(), **in_this_year(PERSON | facts))


def itr1(regime: str, **facts) -> dict:
    return compute_itr1(person(**facts))[f"{regime}_regime"]


def itr2(regime: str, **facts) -> dict:
    return compute_itr2(person2(**facts))[f"{regime}_regime"]


def interest(amount: int) -> dict:
    return {"other_sources": {"other": amount}}


def born(age: int) -> str:
    """A date of birth that makes the person this old at the end of the year."""
    return Fixed(f"{2025 - age}-06-15")


def sale(kind: str, price: int, **facts) -> dict:
    """A sale at `price`, by default of something without cost, held for long."""
    return dict(kind=kind, sale_price=price, cost=0, bought_on="2015-05-01", sold_on=SOLD) | facts
