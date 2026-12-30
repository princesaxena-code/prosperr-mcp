"""Random ITR-3 returns against the second calculator."""
import random

import pytest

from prosperr.itr3 import compute as itr3
from prosperr.itr3.models import Itr3Taxpayer
from prosperr.years import in_year
from tests.second_calculator import business


@pytest.mark.parametrize("year", ["2025-26", "2026-27"])
@pytest.mark.parametrize("seed", range(150))
def test_same_tax_and_losses(year, seed):
    p = business.person(random.Random(seed))
    t = Itr3Taxpayer(**business.facts(p, year))
    with in_year(year):
        for regime in ("new", "old"):
            theirs = business.lowest(p, regime, year)
            ours, position = itr3.income_and_tax(t, regime)
            if theirs is None:
                continue
            assert abs(position.tax - theirs["tax"]) <= 8, (regime, p)
            left, earlier = ours["losses_carried_forward"], ours["earlier_losses_carried_forward"]
            for kind in ("business", "depreciation", "speculation", "specified"):
                assert abs(left[kind] - theirs[kind]) <= 5, (regime, kind)
                assert abs(sum(earlier.get(kind, {}).values()) - theirs["old"][kind]) <= 5, (regime, kind)
