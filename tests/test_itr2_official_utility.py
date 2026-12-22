"""The engine against the department's own ITR-2 Excel utility, line by line, on invented taxpayers."""
import random
from pathlib import Path

import pytest

from prosperr.engine import compute_itr2
from tests.helpers import tp2
from tests.invented import itr2_taxpayer
from tests.official_utility.formulas import Workbook
from tests.official_utility.itr2 import differences

FILE = Path(__file__).parent.parent / "reference/cbdt/utilities/ITR2_AY_26-27_V1.5.zip"
pytestmark = pytest.mark.skipif(not FILE.exists(), reason="the official utility is not in reference/")


@pytest.fixture(scope="module")
def utility():
    return Workbook(FILE)


@pytest.mark.parametrize("seed", range(3))
def test_every_line_matches(utility, seed):
    rng = random.Random(seed)
    for _ in range(100):
        t = itr2_taxpayer(rng)
        result = compute_itr2(t)
        for r in (result["new_regime"], result["old_regime"]):
            assert not differences(utility, t, r), t.model_dump_json(exclude_defaults=True)


def test_a_wrong_figure_is_noticed(utility):
    t = tp2(6000000)
    r = compute_itr2(t)["new_regime"]
    assert differences(utility, t, r) == {}
    assert set(differences(utility, t, {**r, "surcharge": r["surcharge"] + 1})) == {"surcharge"}


@pytest.mark.parametrize("regime, t, line, published, ours", [
    # Exemption at age 60 to 79 is Rs 3 lakh in the old regime (FA 2026 s.2(2) table). One cell has 4 lakh, so it charges nothing.
    ("old_regime", tp2(400000, date_of_birth="1960-06-15", agricultural_income=1000000), "tax_with_cess", 0, 2600),
    # Marginal relief with agricultural income: tax on Rs 50 lakh is worked out at old-regime rates in the new regime.
    ("new_regime", tp2(5175000, agricultural_income=300000), "surcharge", 118500, 70000),
    # Marginal relief with agricultural income: surcharge on Rs 1 crore leaves out the tax on that income. By hand: tax is
    # 29,10,000 and cannot exceed 28,80,000 + 2,88,000 + 1,00,000 with surcharge.
    ("old_regime", tp2(10150000, agricultural_income=300000), "surcharge", 351250, 358000)])
def test_where_the_utility_does_not_follow_the_act(utility, regime, t, line, published, ours):
    r = compute_itr2(t)[regime]
    assert r[line] == ours
    assert differences(utility, t, r, as_published=True)[line] == (published, ours)
    assert differences(utility, t, r) == {}
