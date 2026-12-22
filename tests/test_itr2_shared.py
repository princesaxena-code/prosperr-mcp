"""ITR-2 income shared with or received through others, and families: scenarios 28 to 31. Figures are worked out by hand."""
import pytest

from prosperr.engine import compute_itr2
from tests.helpers import new2, old2, tp2


def child(**kw):
    return dict(whose="minor_child", **kw)


# 28. Income of others (s.60 to 64, 10(32))

def test_minor_childs_income_is_added():
    t = tp2(1000000, income_of_others=[child(other_sources=20000), child(other_sources=900)])
    assert old2(t)["gross_total_income"] == 950000 + 18500  # Rs 1,500 off for the first child, all of the second
    assert new2(t)["gross_total_income"] == 925000 + 20900  # not in the new regime


def test_minor_childs_exemption_comes_off_the_childs_own_income():
    r = old2(tp2(1000000, income_of_others=[child(long_term_112A=150000)]))
    assert r["tax_at_special_rates"]["long_term_112A"]["income"] == 148500 and r["gross_total_income"] == 950000 + 148500


def test_spouses_income_keeps_its_nature():
    r = new2(tp2(2075000, income_of_others=[dict(whose="spouse", salary=400000, short_term_111A=100000, house_property=-50000, crypto=10000)]))
    assert r["salary_of_spouse_taxed_here"] == 400000
    assert r["total_income"] == 2000000 + 400000 + 100000 + 10000  # no house loss in the new regime
    assert r["tax_after_rebate"] == 300000 + 20000 + 3000


# 29. Pass-through income (s.115U, 115UA, 115UB, 115TCA)

def test_fund_income_joins_income_of_the_same_kind():
    t = tp2(2075000, sales=[dict(kind="listed_equity", term="long", sale_price=100000, cost=0)], pass_through=[
        dict(source="investment_fund", long_term_112A=100000, short_term_slab=-30000, other_sources=50000),
        dict(source="business_trust", dividend=20000, house_property=40000)])
    r = new2(t)
    assert r["capital_gains"]["after_losses"] == {"short_term_slab": 0, "long_term_112A": 170000}
    assert r["total_income"] == 2000000 + 170000 + 110000 and r["dividend_with_limited_surcharge"] == 20000
    assert any("Schedule PTI" in s for s in r["schedules_to_fill"])


# 30. Portuguese Civil Code (s.5A)

def test_all_but_salary_is_shared_equally():
    t = tp2(1000000, other_sources=dict(deposit_interest=100000), sales=[dict(kind="listed_equity", term="short", sale_price=60000, cost=0)],
            house_properties=[dict(kind="let_out", annual_rent=100000)],
            spouse_income_5a=dict(other_sources=300000, short_term_111A=-20000, house_property=-30000, crypto=8000))
    r = new2(t)
    assert r["salary"]["income_from_salary"] == 925000
    assert (r["income_from_house_property"], r["other_sources"]["income_from_other_sources"]) == (20000, 200000)
    assert r["total_income"] == 925000 + 20000 + 200000 + 20000 + 4000


def test_savings_interest_deduction_looks_at_half():
    t = dict(other_sources=dict(savings_interest=12000), spouse_income_5a=dict(other_sources=0))
    assert old2(tp2(1000000, **t))["deductions_chapter_via"]["80TTA"] == 6000


# 31. Hindu undivided families

def huf(**kw):
    return tp2(salaries=[], status="huf", **kw)


def test_family_has_no_rebate_or_senior_slabs():
    r = new2(huf(other_sources=dict(deposit_interest=1200000)))
    assert (r["rebate_87A"], r["net_tax"]) == (0, 62400)
    r = old2(huf(date_of_birth="1940-01-01", other_sources=dict(deposit_interest=500000)))
    assert (r["rebate_87A"], r["net_tax"]) == (0, 13000)


def test_family_deductions():
    r = old2(huf(other_sources=dict(deposit_interest=1000000, savings_interest=20000), deductions=dict(
        section_80c=200000, section_80d_self_family=60000, self_family_has_senior=True, section_80dd="disability",
        section_80e=50000, section_80u="severe", section_80ccd1b=50000)))
    assert r["deductions_chapter_via"]["total_allowed"] == 150000 + 50000 + 75000 + 10000
    assert r["warnings"] == ["Not allowed for a Hindu undivided family: 80CCD1B, 80E, 80U"]


def test_family_uses_the_unused_exemption_against_gains():
    r = new2(huf(sales=[dict(kind="listed_equity", term="short", sale_price=500000, cost=0)]))
    assert r["tax_after_rebate"] == 20000


@pytest.mark.parametrize("kw", [dict(salaries=[dict(gross_salary=1)]), dict(income_of_others=[child(other_sources=1)]),
                                dict(other_sources=dict(family_pension=1)),
                                dict(residence="non_resident", other_sources=dict(flat_rate_income=[dict(kind="fpi_dividend", amount=1)]))])
def test_family_cannot_have_personal_income(kw):
    assert compute_itr2(tp2(**{"salaries": [], "status": "huf", **kw}))["issues"]


def test_family_does_not_get_out_of_advance_tax_by_age():
    r = new2(huf(date_of_birth="1940-01-01", other_sources=dict(deposit_interest=1200000)))
    assert r["interest_234C"] > 0
