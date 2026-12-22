"""ITR-2 income from other sources, scenarios 22 to 27. Expected figures are worked out by hand from the Act."""
import pytest

from tests.helpers import new2, old2, tp2


def sources(regime=new2, gross=1000000, **o):
    return regime(tp2(gross, other_sources=o))


def net(**o):
    return sources(**o)["other_sources"]["income_from_other_sources"]


def test_interest_on_loan_for_shares_up_to_a_fifth_of_dividend():
    r = sources(dividend=100000, interest_paid_to_earn_dividend=30000)
    assert r["other_sources"]["income_from_other_sources"] == 80000 and "limited to 20%" in " ".join(r["warnings"])
    assert net(dividend=100000, interest_paid_to_earn_dividend=15000) == 85000


def test_winnings_bear_30_percent_whatever_the_income():
    r = new2(tp2(0, salaries=[], other_sources=dict(flat_rate_income=[dict(kind="lottery", amount=100000), dict(kind="online_games", amount=50000)])))
    assert (r["total_income"], r["rebate_87A"], r["net_tax"]) == (150000, 0, 46800)


def test_worked_case_of_winnings_dividend_and_farm_income():
    t = tp2(1675000, agricultural_income=300000, tds_tcs=250000, other_sources=dict(
        dividend=100000, dividend_by_period=[0, 100000, 0, 0, 0], family_pension=120000,
        flat_rate_income=[dict(kind="lottery", amount=200000, received_on="2025-08-01")]))
    assert [new2(t)[k] for k in ("total_income", "tax_after_rebate", "net_tax")] == [1995000, 268750, 279500]
    assert [old2(t)[k] for k in ("total_income", "tax_after_rebate", "net_tax")] == [2030000, 489000, 508560]


def test_unexplained_income_bears_60_percent_and_25_percent_surcharge():
    r = new2(tp2(0, salaries=[], other_sources=dict(flat_rate_income=[dict(kind="unexplained", amount=1000000)])))
    assert (r["tax_after_rebate"], r["surcharge"], r["cess"], r["net_tax"]) == (600000, 150000, 30000, 780000)


def test_no_deduction_against_income_at_special_rates():
    r = old2(tp2(100000, deductions=dict(section_80c=150000), other_sources=dict(flat_rate_income=[dict(kind="lottery", amount=200000)])))
    assert (r["deductions_chapter_via"]["total_allowed"], r["total_income"]) == (50000, 200000)  # salary is 50,000 after 50,000


# Gifts (s.56(2)(x))

@pytest.mark.parametrize("gifts, taxed", [
    ([("money", 50000, 0)], 0), ([("money", 30000, 0), ("money", 20001, 0)], 50001),
    ([("money", 40000, 0), ("other_property", 40000, 0)], 0),  # each kind has its own Rs 50,000
    ([("land_or_building", 50000, 0), ("land_or_building", 50000, 0)], 0),  # and each land
    ([("land_or_building", 1100000, 1000000)], 0), ([("land_or_building", 1110000, 1000000)], 110000),  # 10% of the price
    ([("land_or_building", 350000, 300000)], 0), ([("land_or_building", 350001, 300000)], 50001),
    ([("other_property", 90000, 30000), ("other_property", 40000, 50000)], 60000)])
def test_gifts(gifts, taxed):
    assert net(gifts=[dict(kind=k, value=v, paid=p) for k, v, p in gifts]) == taxed


def test_insurance_payout_and_interest_on_compensation():
    assert net(insurance_payouts=[dict(received=900000, premiums_paid=600000), dict(received=100000, premiums_paid=150000)]) == 300000
    assert net(compensation_interest=400001) == 200001


def test_machinery_rent_and_expenses():
    assert net(machinery_rent=300000, machinery_rent_expenses=350000, deposit_interest=100000, other_expenses=5000) == 45000


def test_loss_under_other_sources_is_not_carried_forward():
    r = sources(gross=75000, machinery_rent=100000, machinery_rent_expenses=350000)
    assert r["total_income"] == 0 and any("cannot be carried forward" in w for w in r["warnings"])
    assert sources(gross=1000000, machinery_rent=100000, machinery_rent_expenses=350000)["gross_total_income"] == 925000 - 250000


def test_early_provident_fund_bears_the_tax_of_the_earlier_years():
    r = sources(gross=2075000, provident_fund_withdrawn_early=dict(income=300000, tax=45000))
    assert (r["total_income"], r["tax_after_rebate"]) == (2300000, 200000 + 45000)


def test_flat_rates_for_residents():
    kinds = [dict(kind="patent", amount=100000), dict(kind="carbon_credits", amount=200000), dict(kind="gdr_dividend", amount=300000)]
    assert sources(gross=2075000, flat_rate_income=kinds)["tax_after_rebate"] == 200000 + 60000
    r = sources(flat_rate_income=[dict(kind="fpi_income", amount=100000)])
    assert r["total_income"] == 925000 and "only for non-residents" in r["warnings"][0]


# Money paid back by a REIT or InvIT (s.56(2)(xii)): A - B - C, never below zero

@pytest.mark.parametrize("so_far, issue_price, taxed_earlier, taxed", [
    (90000, 100000, 0, 0), (100000, 100000, 0, 0), (130000, 100000, 0, 30000), (130000, 100000, 20000, 10000), (110000, 100000, 20000, 0)])
def test_trust_repayment_is_taxed_above_the_issue_price(so_far, issue_price, taxed_earlier, taxed):
    assert net(trust_repayments=[dict(repaid_so_far=so_far, issue_price=issue_price, taxed_earlier=taxed_earlier)]) == taxed


def test_each_trust_is_looked_at_on_its_own_and_taxed_at_slab_rates():
    trusts = [dict(repaid_so_far=130000, issue_price=100000), dict(repaid_so_far=10000, issue_price=100000)]
    r = sources(gross=2000000, trust_repayments=trusts)
    assert (r["total_income"], r["tax_at_special_rates"]) == (1955000, {})  # 19,25,000 + 30,000
