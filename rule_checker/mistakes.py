"""Mistakes put into the engine for a moment, to test the agent: its cases should notice each one. Two of them we really made earlier."""
from collections.abc import Callable
from contextlib import nullcontext
from datetime import date
from typing import NamedTuple
from unittest.mock import patch

from prosperr.common import RULES
from prosperr.itr2 import exemptions, sales

from .compare import Answer, run
from .rules import BY_ID


class Mistake(NamedTuple):
    rule: str
    name: str
    change: Callable = nullcontext  # makes a context manager that breaks the engine
    facts: Callable[[dict], dict] = dict  # or: what the engine wrongly takes the case to be
    real: bool = False


def _rule(value, *path):
    *parents, last = path
    where = RULES
    for p in parents:
        where = where[p]
    return lambda: patch.dict(where, {last: value})


def _cost_without_sale_price(s, price, long_term):
    return max(s.cost, s.fair_value_2018 or 0) if s.bought_on < date(2018, 2, 1) else s.cost


_add_months = exemptions.add_months
_no_relief = lambda: patch("prosperr.itr2.tax._at_floor", lambda floor, income, tax, *_: (tax, 0))  # noqa: E731

MISTAKES = [
    Mistake("rebate", "Limit of Rs 7 lakh, from the year before", _rule(700000, "new", "rebate_income_limit")),
    Mistake("rebate", "No relief just above the limit", _rule(False, "new", "rebate_marginal_relief")),
    Mistake("house_interest", "Repair loans get the full limit", _rule(200000, "house_property", "self_occupied_interest_cap_repairs_or_old_loan")),
    Mistake("house_interest", "Limit of Rs 1.5 lakh, from before 2014", _rule(150000, "house_property", "self_occupied_interest_cap")),
    Mistake("rent_without_hra", "Yearly limit, whatever the number of months", facts=lambda f: f | {"months": 12}, real=True),
    Mistake("rent_without_hra", "Limit of Rs 2,000 a month, from before 2016", _rule(2000, "deductions", "80gg_cap_per_month")),
    Mistake("itr1_income_limit", "Tax-free share gains left out of the limit", facts=lambda f: f | {"gain_112a": 0}, real=True),
    Mistake("late_fee", "The same fee for smaller incomes", _rule(5000, "late_fee", "up_to_limit")),
    Mistake("late_fee", "Due date a month late", _rule("2026-08-31", "due_date")),
    Mistake("share_gains", "Tax-free part of Rs 1 lakh, from before July 2024", _rule(100000, "special_rates", "long_term_112A", "free")),
    Mistake("share_gains", "Rate of 10%, from before July 2024", _rule(10, "special_rates", "long_term_112A", "percent")),
    Mistake("old_shares", "Value of 2018 not limited to the sale price", lambda: patch.object(sales, "_cost", _cost_without_sale_price)),
    Mistake("old_shares", "Used for shares bought after January 2018 too", _rule("2024-01-01", "capital_gains", "fair_value_2018_if_acquired_before")),
    Mistake("bonds", "No limit on the bonds", _rule(10**9, "capital_gains", "bonds_54ec_cap")),
    Mistake("bonds", "A year to buy the bonds", lambda: patch.object(exemptions, "add_months", lambda d, m: _add_months(d, 12 if m == 6 else m))),
    Mistake("surcharge", "37% above Rs 5 crore, as in the old regime", _rule([[5000000, 10], [10000000, 15], [20000000, 25], [50000000, 37]], "new", "surcharge")),
    Mistake("surcharge", "No marginal relief", _no_relief),
    Mistake("residence", "120 days for visitors never applied", _rule(182, "residence", "days_for_visitor_with_high_income")),
    Mistake("residence", "Ten non-resident years needed instead of nine", _rule(10, "residence", "non_resident_years")),
]


def caught(m: Mistake, answer: Answer) -> bool:
    """Whether a case that agrees with the engine stops agreeing once the mistake is in."""
    before = run(BY_ID[m.rule], answer)
    with m.change():
        after = run(BY_ID[m.rule], answer.model_copy(update={"cases": [c.model_copy(update={"inputs": m.facts(c.inputs)}) for c in answer.cases]}))
    return any(b.agrees and not a.agrees for b, a in zip(before, after))
