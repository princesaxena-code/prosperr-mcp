"""The engine against the department's own ITR-1 Excel utility, line by line, on invented taxpayers.

See tests/official_utility/ for how it works and what it cannot cover (the utility's locked macros).
"""
import random
from datetime import date, timedelta
from pathlib import Path

import pytest

from prosperr.engine import compute_itr1
from prosperr.models import Taxpayer
from tests.helpers import tp
from tests.official_utility.formulas import Workbook
from tests.official_utility.mapping import differences

FILE = Path(__file__).parent.parent / "reference/cbdt/utilities/ITR1_AY_26-27_V1.2.zip"
pytestmark = pytest.mark.skipif(not FILE.exists(), reason="the official utility is not in reference/")
PLAIN_DEDUCTIONS = """section_80c section_80ccd1b section_80d_self_family section_80d_parents section_80ddb section_80e section_80eeb
    donations_80g_100_no_limit donations_80g_50_no_limit donations_80g_100_with_limit donations_80g_50_with_limit
    rent_paid_80gg section_80gga section_80ggc section_80cch""".split()


@pytest.fixture(scope="module")
def utility():
    return Workbook(FILE)


def invented(rng) -> Taxpayer:
    """A random ITR-1 taxpayer. NPS stays within 10% of basic pay: see test_nps_limit_follows_the_act."""
    def some(limit, chance=0.5):
        return rng.randrange(limit) if rng.random() < chance else 0

    def day(start, end):
        return start + timedelta(days=rng.randrange((end - start).days + 1))
    salaries, houses = [], []
    if rng.random() < 0.85:
        gross, pensioner = rng.randrange(100000, 4000000), rng.random() < 0.15
        basic = gross * rng.randrange(30, 60) // 100
        salaries = [dict(
            employer_category="pensioner" if pensioner else rng.choice(["central_government", "state_government", "psu", "other"]),
            gross_salary=gross, basic_plus_da=basic, hra_received=some(gross // 4), rent_paid=some(600000, 0.8), metro=rng.random() < 0.5,
            other_exempt_allowances_old_regime_only=some(50000), exempt_allowances_both_regimes=some(gross // 4, 0.15),
            professional_tax=some(2500), entertainment_allowance=some(9000, 0.2),
            employer_nps_80ccd2=0 if pensioner else some(basic // 12))]
    for _ in range(rng.choice([0, 0, 1, 1, 2])):
        if rng.random() < 0.5:
            houses.append(dict(kind="self_occupied", loan_interest=some(300000), repairs_or_pre_1999_loan=rng.random() < 0.2))
        else:
            rent = rng.randrange(1000, 600000)
            houses.append(dict(kind="let_out", annual_rent=rent, unrealised_rent=some(rent, 0.2), municipal_taxes_paid=some(20000),
                               arrears_of_rent_received=some(50000, 0.1), loan_interest=some(200000)))
    deductions = {k: some(200000, 0.35) for k in PLAIN_DEDUCTIONS} | {
        "section_80ccd1": some(3000), rng.choice(["section_80ee", "section_80eea"]): some(200000, 0.3),
        "parents_senior": rng.random() < 0.5, "section_80ddb_patient_senior": rng.random() < 0.5,
        "section_80dd": rng.choice(["none", "none", "disability", "severe"]),
        "section_80u": rng.choice(["none", "none", "disability", "severe"])}
    return Taxpayer(
        date_of_birth=day(date(1940, 1, 1), date(2004, 1, 1)), filing_date=day(date(2026, 4, 1), date(2026, 12, 31)),
        salaries=salaries, house_properties=houses, deductions=deductions,
        other_sources=dict(savings_interest=some(60000), deposit_interest=some(300000), dividend=some(100000),
                           family_pension=some(300000, 0.15), other=some(900000, 0.3)),
        ltcg_112a=some(125000, 0.3), tds_tcs=some(500000), relief_section_89=some(20000, 0.1),
        advance_tax=[dict(paid_on=day(date(2025, 4, 1), date(2026, 3, 31)), amount=some(150000)) for _ in range(rng.randrange(3))])


@pytest.mark.parametrize("seed", range(4))
def test_every_line_matches(utility, seed):
    rng, compared = random.Random(seed), 0
    for _ in range(150):
        t = invented(rng)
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
