"""The engine against the department's own ITR-1 Excel utility, line by line, on invented taxpayers.

See tests/official_utility/ for how it works and what it cannot cover (the utility's locked macros).
"""
import random
from pathlib import Path

import pytest

from prosperr.engine import compute_itr1
from tests.helpers import tp
from tests.invented import itr1_taxpayer
from tests.official_utility.formulas import Workbook
from tests.official_utility.mapping import differences

FILE = Path(__file__).parent.parent / "reference/cbdt/utilities/ITR1_AY_26-27_V1.2.zip"
pytestmark = pytest.mark.skipif(not FILE.exists(), reason="the official utility is not in reference/")


@pytest.fixture(scope="module")
def utility():
    return Workbook(FILE)


@pytest.mark.parametrize("seed", range(4))
def test_every_line_matches(utility, seed):
    rng, compared = random.Random(seed), 0
    for _ in range(150):
        t = itr1_taxpayer(rng)
        result = compute_itr1(t)
        for r in (result["new_regime"], result["old_regime"]):
            if "net_tax" in r and not any("ITR-2" in issue for issue in r["issues"]):
                compared += 1
                assert not differences(utility, t, r), t.model_dump_json(exclude_defaults=True)
    assert compared > 250


def test_a_wrong_figure_is_noticed(utility):
    t = tp(1500000)
    r = compute_itr1(t)["new_regime"]
    assert differences(utility, t, r) == {}
    assert set(differences(utility, t, {**r, "cess": r["cess"] + 1})) == {"cess"}


def test_nps_limit_follows_the_act(utility):
    """The utility takes 10% or 14% of the whole salary. s.80CCD counts only basic pay and DA, so the engine allows less."""
    t = tp(1500000, {"basic_plus_da": 600000, "employer_nps_80ccd2": 200000})
    r = compute_itr1(t)["new_regime"]
    assert differences(utility, t, r)["80CCD(2)"] == (200000, 84000)
