"""Check the engine against figures from an OUTSIDE authority, not from us.

Why this file is separate: every other test states expected numbers that we worked
out from the same rules the engine uses. If we misread a rule, the engine and the
test would be wrong together and still pass. The numbers here come instead from the
Income Tax Department's own Income Tax Calculator, so a wrong reading of a rule shows
up as a mismatch.

    https://incometaxindia.gov.in  ->  Tax Information and Services  ->  Tax tools
    ->  Income Tax Calculator      (Income Tax Act, 2025 version, tax year 2026-27)

IMPORTANT - what the calculator's input means:
  Its "Net taxable income" field is the income AFTER the standard deduction and every
  Chapter VI-A deduction - i.e. our `total_income`, not gross salary. The calculator
  does NOT take salary or apply the standard deduction itself; it only turns a net
  taxable income into tax. So these cases feed the SAME net taxable income to both
  sides, and check the slab tax, the 87A rebate, the cess and the total. They verify
  the tax-on-income layer, not the salary/HRA/deduction layer (other tests cover that).

HOW TO ADD A CASE (no tokens, a couple of minutes each):
  1. In the calculator pick: tax year 2026-27; Taxpayer = Person; the Category (Age);
     residential status Resident; "opting out of the new tax regime" = No for the new
     regime or Yes for the old; and type the case's net taxable income.
  2. Read the four Result boxes and paste them into OFFICIAL below:
       income_tax -> "Income Tax"                         (before rebate and cess)
       rebate     -> "Exemption under section 156"        (the 87A rebate; 0 if none)
       cess       -> "Health and Education Cess"
       total_tax  -> "total tax liability"
  3. Run:  .venv/bin/python -m pytest tests/test_official_figures.py -q
     An unfilled case is skipped, not failed. On a mismatch the test prints both sides.

Keep every net taxable income at or below Rs 50 lakh, where surcharge is nil, so the
comparison stays clean (the engine does not compute surcharge; ITR-1 stops at 50 lakh).
Do NOT paste the engine's own output here - that would make this a copy of the engine.
"""
import pytest

from prosperr.engine import compute_itr1, compute_special_return
from prosperr.models import SpecialReturn, Taxpayer

# Age category -> a date of birth that lands in that band for FY 2025-26.
DOB = {"below_60": "1990-06-15", "senior": "1960-06-15", "super_senior": "1944-06-15"}

# Each case: the net taxable income and who the taxpayer is. `regime` "new" means
# "opting out" = No on the portal; "old" means Yes.
CASES = {
    "new_below60_1275000": dict(nti=1275000, regime="new", age="below_60"),
    "new_below60_1200000": dict(nti=1200000, regime="new", age="below_60"),
    "new_below60_1600000": dict(nti=1600000, regime="new", age="below_60"),
    "new_below60_2500000": dict(nti=2500000, regime="new", age="below_60"),
    "old_below60_1000000": dict(nti=1000000, regime="old", age="below_60"),
    "old_senior_800000":   dict(nti=800000,  regime="old", age="senior"),
    "old_super_800000":    dict(nti=800000,  regime="old", age="super_senior"),
}

# Figures read from the official calculator (IT Dept Income Tax Calculator, Income Tax
# Act 2025 version, tax year 2026-27), confirmed 2026-12-22. Empty {} = not checked yet.
OFFICIAL: dict[str, dict] = {
    "new_below60_1275000": {"income_tax": 71250, "rebate": 0, "cess": 2850, "total_tax": 74100},
    "new_below60_1200000": {"income_tax": 60000, "rebate": 60000, "cess": 0, "total_tax": 0},
    "new_below60_1600000": {"income_tax": 120000, "rebate": 0, "cess": 4800, "total_tax": 124800},
    "new_below60_2500000": {"income_tax": 330000, "rebate": 0, "cess": 13200, "total_tax": 343200},
    "old_below60_1000000": {"income_tax": 112500, "rebate": 0, "cess": 4500, "total_tax": 117000},
    "old_senior_800000": {"income_tax": 70000, "rebate": 0, "cess": 2800, "total_tax": 72800},
    "old_super_800000": {"income_tax": 60000, "rebate": 0, "cess": 2400, "total_tax": 62400},
}

# Official result box -> engine line.
LINES = {"income_tax": "tax_at_slab_rates", "rebate": "rebate_87A", "cess": "cess", "total_tax": "net_tax"}


@pytest.mark.parametrize("case_id", CASES)
def test_engine_matches_official_calculator(case_id):
    expected = OFFICIAL.get(case_id) or {}
    if not expected:
        c = CASES[case_id]
        pytest.skip(f"No official figures yet: net taxable income {c['nti']:,}, {c['regime']} regime, {c['age']}")

    c = CASES[case_id]
    # Feed the net taxable income as plain other-source income: no standard deduction and
    # no Chapter VI-A deduction apply to it, so the engine's total_income equals `nti`.
    t = Taxpayer(date_of_birth=DOB[c["age"]], filing_date="2026-07-20",
                 other_sources={"other": c["nti"]})
    r = compute_itr1(t)[f"{c['regime']}_regime"]
    assert r["usable"], f"{case_id}: engine will not treat this as ITR-1: {r['issues']}"
    assert r["total_income"] == c["nti"], f"{case_id}: fed {c['nti']}, engine total_income {r['total_income']}"

    mismatches = {k: {"engine": r[LINES[k]], "official": expected[k]}
                  for k in LINES if k in expected and r[LINES[k]] != expected[k]}
    assert not mismatches, f"{case_id} differs from the official calculator: {mismatches}"


# --- Interest --------------------------------------------------------------------
# From the department's "Interest under Sections 234A/234B/234C/234D" calculator (Income-tax Act 1961 version, AY 2026-27),
# read on 22 Dec 2026 with tax 1,24,800 and TDS 24,837, so 99,963 is due.

def interest(filed_on="2026-07-20", advance=()):
    t = Taxpayer(date_of_birth="1990-06-15", filing_date=filed_on, other_sources={"other": 1600000}, tds_tcs=24837,
                 advance_tax=[{"paid_on": d, "amount": a} for d, a in advance])
    if filed_on <= "2026-12-31":
        return compute_itr1(t)["new_regime"]
    return compute_special_return(t, SpecialReturn(filed_under="142(1)", filing_date=filed_on, notice_or_order_date=filed_on,
                                                   reply_by=filed_on))["new_regime"]


def test_234c_matches_official_calculator():
    assert interest()["interest_234C"] == 447 + 1347 + 2247 + 999


@pytest.mark.parametrize("advance,official", [((), 6993), ((("2025-12-10", 50000),), 3493)])
def test_234b_matches_official_calculator(advance, official):
    assert interest("2026-10-05", advance)["interest_234B"] == official


def test_234a_matches_official_calculator():
    assert interest("2027-06-10")["interest_234A"] == 10989


def test_234c_small_shortfall_follows_the_act():
    """The calculator also charges 87 for June, giving 640. The Act (s.234C(1)(a), proviso) charges nothing for June once
    12% is paid: 12,000 here against 11,996."""
    paid = [("2025-06-10", 12000), ("2025-09-10", 20000), ("2025-12-10", 40000), ("2026-03-10", 20000)]
    assert interest(advance=paid)["interest_234C"] == 640 - 87
