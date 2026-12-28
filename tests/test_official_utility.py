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
pytestmark = [pytest.mark.skipif(not FILE.exists(), reason="the official utility is not in reference/"), pytest.mark.usefixtures("portal")]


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


def test_donations_and_rent_that_never_settle(utility):
    """In whole rupees 80G and 80GG keep moving between 86,491 with 29,902 and 86,492 with 29,901. Exactly they are 86,491.22 and 29,901.52."""
    t = tp(1574367, dict(other_exempt_allowances_old_regime_only=34114, exempt_allowances_both_regimes=173361, professional_tax=909,
                         basic_plus_da=834414, employer_nps_80ccd2=30413, employer_category="state_government"), filing_date="2026-07-20",
           house_properties=[dict(kind="let_out", annual_rent=288948, municipal_taxes_paid=2583)],
           other_sources=dict(savings_interest=14012, deposit_interest=220510), deductions=dict(
               section_80ccd1=2550, section_80d_parents=171096, parents_senior=True, section_80dd="disability", section_80ddb=23849, section_80e=100203,
               donations_80g_100_no_limit=8574, donations_80g_50_no_limit=21002, donations_80g_50_with_limit=185521, rent_paid_80gg=159075,
               section_80gga=80719))
    r = compute_itr1(t)["old_regime"]
    assert differences(utility, t, r) == {}
    assert r["deductions_chapter_via"]["80G"] + r["deductions_chapter_via"]["80GG"] == 116393


def test_nps_limit_follows_the_act(utility):
    """The utility takes 10% or 14% of the whole salary. s.80CCD counts only basic pay and DA, so the engine allows less."""
    t = tp(1500000, {"basic_plus_da": 600000, "employer_nps_80ccd2": 200000})
    r = compute_itr1(t)["new_regime"]
    assert differences(utility, t, r)["80CCD(2)"] == (200000, 84000)
