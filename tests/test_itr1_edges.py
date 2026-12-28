"""Edge cases and invariants for ITR-1 (AY 2026-27). Expected figures worked out by hand.

These target spots the earlier suites touch lightly: the income-limited house-property
set-off, the Rs 50 lakh ceiling where rounding decides it, standard-deduction capping,
HRA added up across employers, the self-occupied interest caps, and s.89 relief. The
sweep at the end asserts rules that must hold for every income, not just chosen ones.
"""
import pytest

from prosperr.engine import compute_itr1, compute_itr2, pct
from prosperr.models import Taxpayer
from tests.helpers import new, old, tp
from tests.test_consistency import as_itr2


def ded(r):
    return r["deductions_chapter_via"]


# --- House property loss set-off ------------------------------------------------

def test_setoff_limited_by_available_income_forces_itr2():
    """A let-out loss under the Rs 2 lakh cap but above the year's other income:
    the part that cannot be set off must be carried forward, which needs ITR-2."""
    house = {"kind": "let_out", "annual_rent": 100000, "loan_interest": 250000}  # 70,000 - 2,50,000 = -1,80,000
    t = tp(200000, house_properties=[house])  # old salary income only 1,50,000
    r = old(t)
    assert not r["usable"]
    assert any("carried forward" in m for m in r["issues"])
    # The new regime ignores the loss instead of refusing the form.
    assert new(t)["usable"] and new(t)["income_from_house_property"] == 0 and new(t)["warnings"]


def test_setoff_exactly_uses_up_available_income():
    """Loss equal to the other income is fully set off, with no carry-forward."""
    house = {"kind": "let_out", "annual_rent": 100000, "loan_interest": 220000}  # loss 1,50,000
    t = tp(200000, house_properties=[house])  # old salary income 1,50,000
    r = old(t)
    assert r["usable"] and r["income_from_house_property"] == -150000
    assert r["total_income"] == 0


# --- The Rs 50 lakh ceiling, where rounding is the deciding factor ---------------

@pytest.mark.parametrize("gross,usable,total_income", [
    (5075000, True, 5000000),   # exactly at the limit
    (5075004, True, 5000000),   # 50,00,004 rounds down to the limit, so it is allowed
    (5075060, False, None),     # 50,00,060 stays above the limit
])
def test_fifty_lakh_boundary_depends_on_rounding(gross, usable, total_income):
    r = new(tp(gross))
    assert r["usable"] is usable
    if usable:
        assert r["total_income"] == total_income
    else:
        assert any("above Rs 50 lakh" in m for m in r["issues"])


def test_tax_free_share_gains_count_towards_fifty_lakh():
    """s.112A(1) keeps the gain in total income, so Rule 12 sends the person to ITR-2, where surcharge is due. By hand for 50,50,000 with
    a gain of 1,00,000: tax on 49,50,000 is 10,65,000 and 10% is 1,06,500. Together they cannot exceed the tax on 50 lakh, 10,80,000, plus
    50,000. Of 50 lakh at most the lower-taxed gain is counted first, so that tax is on 49 lakh at slab rates: 10,50,000."""
    t = tp(5025000, ltcg_112a=100000)
    r = new(t)
    assert not r["usable"] and "counting LTCG" in r["issues"][0] and "net_tax" not in r
    two = compute_itr2(as_itr2(t))["new_regime"]
    assert (two["total_income"], two["tax_after_rebate"], two["surcharge"], two["net_tax"]) == (5050000, 1065000, 35000, 1144000)
    assert new(tp(4975000, ltcg_112a=100000))["usable"]  # exactly 50,00,000


# --- Standard deduction never exceeds the salary --------------------------------

@pytest.mark.parametrize("regime_fn,cap", [(new, 75000), (old, 50000)])
def test_standard_deduction_capped_at_small_salary(regime_fn, cap):
    r = regime_fn(tp(40000))
    assert r["salary"]["standard_deduction"] == 40000  # not the full cap
    assert r["salary"]["income_from_salary"] == 0       # never negative
    big = regime_fn(tp(1000000))
    assert big["salary"]["standard_deduction"] == cap   # full cap once salary is large enough


# --- HRA is worked out per employer and then added up ---------------------------

def test_hra_added_across_two_employers():
    """One metro period, one non-metro period, each with its own least-of-three."""
    t = Taxpayer(date_of_birth="1990-01-01", filing_date="2026-07-20", salaries=[
        {"gross_salary": 700000, "basic_plus_da": 300000, "hra_received": 120000, "rent_paid": 180000, "metro": True},
        {"gross_salary": 700000, "basic_plus_da": 300000, "hra_received": 150000, "rent_paid": 108000, "metro": False},
    ])
    # metro: min(1,20,000; 1,80,000-30,000; 1,50,000) = 1,20,000. non-metro: min(1,50,000; 78,000; 1,20,000) = 78,000.
    assert old(t)["salary"]["hra_exemption"] == 198000
    assert old(t)["salary"]["income_from_salary"] == 1400000 - 198000 - 50000
    assert new(t)["salary"]["hra_exemption"] == 0  # no HRA in the new regime


# --- Self-occupied interest: the Rs 2 lakh cap and the Rs 30,000 sub-cap ---------

def test_self_occupied_interest_capped_at_two_lakh():
    t = tp(1000000, house_properties=[{"kind": "self_occupied", "loan_interest": 250000}])
    assert old(t)["income_from_house_property"] == -200000  # capped
    assert new(t)["income_from_house_property"] == 0        # not allowed at all in the new regime


def test_two_self_occupied_combine_under_one_cap_with_repairs_sub_cap():
    t = tp(1000000, house_properties=[
        {"kind": "self_occupied", "loan_interest": 150000},
        {"kind": "self_occupied", "loan_interest": 50000, "repairs_or_pre_1999_loan": True},  # limited to 30,000
    ])
    assert old(t)["income_from_house_property"] == -(150000 + 30000)


# --- Section 89 relief reduces tax but cannot go below zero ---------------------

def test_section_89_relief_cannot_exceed_the_tax():
    base = new(tp(1500000))["net_tax"]  # 97,500
    assert base == 97500
    assert new(tp(1500000, relief_section_89=50000))["net_tax"] == base - 50000
    r = new(tp(1500000, relief_section_89=200000))  # more relief than tax
    assert r["relief_89"] == base and r["net_tax"] == 0


# --- 80TTA covers only savings interest, capped at Rs 10,000 (non-senior) -------

def test_80tta_cap_and_scope_for_non_senior():
    r = old(tp(700000, other_sources={"savings_interest": 25000, "deposit_interest": 40000}))
    assert ded(r) == {"80TTA": 10000, "total_allowed": 10000}  # FD interest is not covered by 80TTA


# --- Invariants that must hold for every income ---------------------------------

INCOMES = list(range(0, 5075001, 25000))


@pytest.mark.parametrize("regime", ["new", "old"])
def test_tax_is_monotonic_and_well_formed_across_incomes(regime):
    previous = -1
    for gross in INCOMES:
        r = compute_itr1(tp(gross))[f"{regime}_regime"]
        if not r["usable"]:
            continue
        # Never a negative tax, and never both a payable and a refund.
        assert r["net_tax"] >= 0
        assert not (r["tax_payable"] > 0 and r["refund"] > 0)
        # The rebate cannot wipe out more than the slab tax, and cess is 4% of what is left.
        assert 0 <= r["rebate_87A"] <= r["tax_at_slab_rates"]
        assert r["cess"] == pct(r["tax_at_slab_rates"] - r["rebate_87A"], 4)
        # More salary never means less tax.
        assert r["net_tax"] >= previous, f"{regime}: net tax fell at gross {gross}"
        previous = r["net_tax"]


# --- Rounding, as in the official utility ----------------------------------------

def test_total_income_is_rounded_together_with_tax_free_ltcg():
    r = new(tp(1075004, ltcg_112a=100003))
    assert (r["income_taxed_at_slab_rates"], r["total_income"]) == (1000000, 1100010)


def test_old_regime_rebate_uses_the_rounded_total_income():
    # 4,90,002 + 10,002 = 5,00,004, which s.288A rounds to 5,00,000.
    r = old(tp(540002, ltcg_112a=10002))
    assert (r["total_income"], r["net_tax"]) == (500000, 0)


@pytest.mark.parametrize("pension,deduction", [(44506, 14835), (44507, 14836)])
def test_one_third_of_family_pension_is_to_the_nearest_rupee(pension, deduction):
    r = new(tp(other_sources={"family_pension": pension}, salaries=[]))
    assert r["other_sources"]["family_pension_deduction"] == deduction


def test_agniveer_limit_is_to_the_nearest_rupee():
    r = new(tp(100002, {"employer_category": "central_government"}, deductions={"section_80cch_government": 60000}))
    assert r["deductions_chapter_via"]["80CCH"] == 46201
