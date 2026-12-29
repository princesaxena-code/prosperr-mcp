"""ITR-2 for income of 2026-27 against a second calculation, on random people. For a longer run: ROUNDS=20"""
import os
import random

import pytest

from prosperr.engine import compute_itr2
from prosperr.itr2.models import Itr2Taxpayer
from prosperr.years import RULES, in_year
from tests.helpers import tp2
from tests.second_calculator import itr2

ROUNDS = int(os.environ.get("ROUNDS", 1))
NEXT = dict(income_year="2026-27", filing_date="2027-07-20", salaries=[])


def _differences(seed: str, people: int) -> tuple[int, list]:
    rng, compared, found = random.Random(seed), 0, []
    for _ in range(people):
        p = itr2.person(rng)
        result = compute_itr2(Itr2Taxpayer(**itr2.facts(p)))
        for regime in ("new", "old"):
            theirs, ours = itr2.compute(p, regime), result[f"{regime}_regime"]
            if theirs:
                compared += 1
                if wrong := {k: (float(v), ours[k]) for k, v in theirs.items() if abs(v - ours[k]) > 5}:  # total income is rounded to Rs 10
                    found.append((regime, wrong, {k: v for k, v in p.items() if v}))
    return compared, found


@pytest.mark.parametrize("seed", range(4))
def test_tax_on_mixed_income(seed):
    compared, found = _differences(f"next year itr2 {seed}", 400 * ROUNDS)
    assert compared > 700 * ROUNDS and not found, found[:3]


@pytest.mark.parametrize("path, wrong", [
    (("new", "family_pension_cap"), 15000), (("new", "standard_deduction"), 50000), (("new", "slabs", 2, 1), 11), (("cess_percent",), 3), (("buyback",), "dividend"),
    (("special_rates", "unexplained", "percent"), 60), (("special_rates", "long_term_112A", "free"), 100000), (("special_rates", "short_term_111A", "percent"), 15),
    (("surcharge_limit_on_dividends_and_gains",), 25), (("old", "surcharge", 3, 1), 25)])
def test_a_wrong_rule_is_noticed(path, wrong):
    """Otherwise the match above would prove nothing."""
    *way, last = path
    with in_year("2026-27"):
        place = RULES
        for step in way:
            place = place[step]
        right, place[last] = place[last], wrong
        try:
            assert _differences("planted", 200)[1]
        finally:
            place[last] = right


def test_more_income_never_costs_more_than_itself():
    """Mixed income near the limits, where the second calculation gives no answer."""
    rng = random.Random("next year limits")
    for _ in range(400 * ROUNDS):
        limit = rng.choice([1200000, 5000000, 10000000, 20000000, 50000000])
        shares = [rng.random() for _ in range(5)]
        short, long, lottery, dividend, interest = (int((limit + rng.randrange(-20000, limit // 10)) * x / sum(shares)) for x in shares)
        more, year = rng.choice([1000, 20000, 200000]), dict(kind="listed_equity", sold_on="2026-09-01", cost=0)
        if lottery + interest <= 20000000 < lottery + interest + more and limit == 50000000:
            continue  # the law has a jump here: test below

        def tax(extra):
            return compute_itr2(tp2(0, **NEXT, sales=[year | dict(sale_price=short, bought_on="2026-04-02"), year | dict(sale_price=long, bought_on="2020-01-01")],
                                    other_sources=dict(deposit_interest=interest + extra, dividend=dividend, flat_rate_income=[dict(kind="lottery", amount=lottery)])))
        before, after = tax(0), tax(more)
        for regime in ("new_regime", "old_regime"):
            assert -2 <= after[regime]["net_tax"] - before[regime]["net_tax"] <= more * 1.04 + 3, (limit, short, long, lottery, dividend, interest, more, regime)


def test_the_jump_that_is_in_the_law():
    """Total income above Rs 5 crore, and the part other than dividends and gains goes past Rs 2 crore: surcharge on it goes from 15% to 25%.
    The relief of FA 2026 s.3(5) looks only at total income, so it does not help."""
    def surcharge(interest):
        gain = dict(kind="listed_equity", sold_on="2026-09-01", bought_on="2020-01-01", sale_price=40000000, cost=0)
        return compute_itr2(tp2(0, **NEXT, sales=[gain], other_sources=dict(deposit_interest=interest)))["new_regime"]["surcharge"]
    # By hand: tax on 2 crore is 3,00,000 + 30% of 1,76,00,000 = 55,80,000, and 10% more of that is 5,58,000
    assert 558000 <= surcharge(20001000) - surcharge(20000000) <= 558200
