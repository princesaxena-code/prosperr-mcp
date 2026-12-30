"""Random ITR-4 returns of both years against the second calculator: profit, income, tax and interest. For a longer run: ROUNDS=20."""
import os
import random

import pytest

from prosperr.engine import compute_itr4
from prosperr.itr4_models import Itr4Taxpayer
from tests.second_calculator import itr4
from tests.second_calculator.people import DONATIONS

ROUNDS = int(os.environ.get("ROUNDS", 1))
LINES = ("gross_total_income", "total_income", "tax_after_rebate", "cess", "net_tax", "interest_234A", "interest_234B", "interest_234C")


def differences(p: dict, regime: str) -> dict | None:
    """{line: (ours, theirs)}, or None where the second calculator cannot tell. Paise in the presumed profit can move the income, and near Rs 12 lakh the tax, by one step of Rs 10."""
    theirs = itr4.compute(p, regime)
    ours = compute_itr4(Itr4Taxpayer(**p)).get(f"{regime}_regime", {})
    if theirs is None or "net_tax" not in ours:
        return None
    return {k: (ours[k], theirs[k]) for k in LINES if k in theirs and abs(ours[k] - theirs[k]) > 11}


@pytest.mark.parametrize("year", ["2025-26", "2026-27"])
@pytest.mark.parametrize("seed", range(3))
def test_same_income_tax_and_interest(year, seed):
    rng, compared = random.Random(f"second itr4 {seed}"), 0
    for _ in range(300 * ROUNDS):
        p = itr4.person(rng, year)
        p["deductions"] |= dict.fromkeys((*DONATIONS, "rent_paid_80gg"), 0)  # settled in whole rupees by the engine: see test_second_calculator.py
        for regime in ("new", "old"):
            found = differences(p, regime)
            assert not found, (found, regime, p)
            compared += found is not None
    assert compared > 300 * ROUNDS
