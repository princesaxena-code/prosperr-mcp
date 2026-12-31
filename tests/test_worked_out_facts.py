"""Figures the engine works out from facts: retirement payments, employer funds, relief for arrears, rent, interest before a house was ready,
assets given to a firm and a promoter's buy-back. Every figure is worked out by hand from the Act."""
import pytest
from pydantic import ValidationError

from prosperr.engine import compute_itr1, compute_itr2
from tests.business_helpers import NEXT
from tests.helpers import new, new2, old, old2, tp, tp2

GROSS = 5000000


def exempt(category="other", form=tp2, **benefits):
    r = new2(form(GROSS, dict(employer_category=category, retirement_benefits=benefits)))
    return r["salary"]["other_exempt_allowances"]


def gratuity(received=800000, act=True, salary=60000, years=19, extra=7, **kw):
    return dict(received=received, under_gratuity_act=act, monthly_salary=salary, years=years, extra_months=extra, **kw)


# ---- s.10(10) to 10(10C)

@pytest.mark.parametrize("given, expected", [
    (gratuity(), 692308),  # 60,000 x 15 x 20 / 26: seven months count as a year
    (gratuity(extra=6), 657692),  # x 19
    (gratuity(act=False), 570000),  # 60,000 x 19 / 2: only completed years
    (gratuity(received=500000), 500000),
    (gratuity(received=3000000, salary=300000, years=30), 2000000),  # the limit
    (gratuity(received=3000000, under_government_rules=True), 3000000),
])
def test_gratuity(given, expected):
    assert exempt(gratuity=given) == expected


def test_gratuity_limit_covers_earlier_years_and_other_employers():
    big = gratuity(received=1500000, salary=300000, years=30)
    assert exempt(gratuity=big, gratuity_exempt_earlier=800000) == 1200000
    job = dict(gross_salary=2000000, retirement_benefits=dict(gratuity=big))
    assert new2(tp2(salaries=[job, job]))["salary"]["other_exempt_allowances"] == 2000000


@pytest.mark.parametrize("days, years, received, expected", [
    (400, 20, 1000000, 900000),  # ten months of 90,000
    (200, 20, 1000000, 600000),  # 200 days
    (400, 5, 1000000, 450000),  # at most 30 days a year: 150
    (400, 20, 300000, 300000),
])
def test_leave(days, years, received, expected):
    assert exempt(leave_encashment=dict(received=received, monthly_salary=90000, days_unused=days, years=years)) == expected


def test_commuted_pension():
    p = dict(received=600000, value_of_whole_pension=1500000)
    assert exempt(commuted_pension=p | dict(got_gratuity=True)) == 500000  # a third
    assert exempt(commuted_pension=p) == 600000  # up to half
    assert exempt(commuted_pension=p | dict(got_gratuity=True, wholly_exempt=True)) == 600000


def test_retrenchment_and_voluntary_retirement():
    r = dict(received=700000, fifteen_days_average_pay=15000, years=10, extra_months=7)
    assert exempt(retrenchment=r) == 165000
    assert exempt(retrenchment=r | dict(fifteen_days_average_pay=60000)) == 500000
    assert exempt(retrenchment=r | dict(approved_scheme=True)) == 700000
    assert exempt(voluntary_retirement=800000) == 500000
    assert exempt(voluntary_retirement=800000, voluntary_retirement_exempt_earlier=True) == 0


def test_government_employees_have_no_limit():
    leave = dict(received=3000000, monthly_salary=90000, days_unused=300, years=30)
    assert exempt("central_government", leave_encashment=leave) == 3000000
    assert exempt("psu", leave_encashment=leave) == 900000


def test_retirement_benefits_work_in_itr1_and_next_year():
    s = dict(retirement_benefits=dict(gratuity=gratuity()))
    assert new(tp(2000000, s))["salary"]["other_exempt_allowances"] == 692308
    assert new2(tp2(GROSS, s, **NEXT))["salary"]["other_exempt_allowances"] == 692308


@pytest.mark.parametrize("salary", [
    dict(retirement_benefits=dict(voluntary_retirement=6000000)),  # more than the salary
    dict(retirement_benefits=dict(voluntary_retirement=1), employer_category="pensioner"),
    dict(retirement_benefits=dict(voluntary_retirement=1), retirement_pay=dict(voluntary_retirement=1), exempt_allowances_both_regimes=1),
])
def test_retirement_benefits_refused(salary):
    with pytest.raises(ValidationError):
        tp2(GROSS, salary)


# ---- s.17(2)(vii), (viia) and Rule 3B

def test_employer_funds():
    f = dict(contributed=950000, earlier_excess=300000, earlier_income_taxed=40000, income_of_year=288000, opening_balance=3000000, closing_balance=4200000)
    assert new2(tp2(GROSS, employer_funds=f))["salary"]["gross_salary"] == GROSS + 200000 + 35200  # (1,00,000 + 3,40,000) x 8%
    assert new2(tp2(GROSS, employer_funds=f | dict(already_in_gross_salary=50000)))["salary"]["gross_salary"] == GROSS + 185200
    assert new2(tp2(GROSS, employer_funds=dict(contributed=750000)))["salary"]["gross_salary"] == GROSS


def test_earlier_excess_counts_only_up_to_the_opening_balance():
    f = dict(contributed=0, earlier_excess=500000, income_of_year=10000, opening_balance=100000, closing_balance=100000)
    assert new2(tp2(GROSS, employer_funds=f))["salary"]["gross_salary"] == GROSS + 10000


def test_large_nps_contribution_is_asked_about():
    s = dict(employer_nps_80ccd2=800000, basic_plus_da=4000000)
    asked = lambda **kw: any(q["id"].startswith("employer_funds") for q in compute_itr2(tp2(9000000, s, **kw))["questions"])
    assert asked() and not asked(employer_funds=dict(contributed=800000))


# ---- s.89, Rule 21A

ARREARS = dict(kind="arrears", amount=300000, earlier_years=[dict(amount=300000, total_income=900000, tax=80000, tax_with_addition=120000)])


@pytest.mark.parametrize("compute, person", [(new, tp), (new2, tp2)])
def test_relief_for_arrears(compute, person):
    """Tax on 19,25,000 is 1,92,400 and on 16,25,000 is 1,30,000. The 62,400 between them, less 40,000."""
    r = compute(person(2000000, late_salary=[ARREARS]))
    assert r["relief_89"] == 22400 and r["net_tax"] == 170000


def test_relief_depends_on_the_regime():
    """Old regime: 3,00,000 taxed at 30% is 93,600 with cess."""
    assert old(tp(2000000, late_salary=[ARREARS]))["relief_89"] == 53600


def test_no_relief_when_the_earlier_tax_is_higher():
    late = ARREARS | dict(earlier_years=[dict(amount=300000, total_income=2000000, tax=300000, tax_with_addition=393600)])
    assert new(tp(2000000, late_salary=[late]))["relief_89"] == 0


def test_relief_for_gratuity_at_average_rates():
    """3,00,000 x (1,92,400 / 19,25,000 - 60,000 / 10,00,000)."""
    year = dict(total_income=900000, tax_with_addition=60000)
    late = dict(kind="gratuity", amount=300000, years_of_service=20, earlier_years=[year] * 3)
    assert new(tp(2000000, late_salary=[late]))["relief_89"] == 11984
    assert new(tp(2000000, late_salary=[late | dict(years_of_service=4, earlier_years=[])]))["relief_89"] == 0
    with pytest.raises(ValidationError):
        tp(2000000, late_salary=[late | dict(years_of_service=10)])  # two years, not three


def test_relief_for_arrears_of_family_pension():
    """Pension 20,00,000 less 25,000: tax on 19,75,000 is 2,02,800, on 16,75,000 it is 1,40,400."""
    r = new(tp(salaries=[], other_sources=dict(family_pension=2000000), late_salary=[ARREARS | dict(of_family_pension=True)]))
    assert r["relief_89"] == 202800 - 140400 - 40000


def test_no_relief_beside_an_exempt_voluntary_retirement():
    year = dict(total_income=900000, tax_with_addition=60000)
    late = dict(kind="compensation", amount=300000, earlier_years=[year] * 3)
    s = dict(retirement_benefits=dict(voluntary_retirement=800000))
    r = new2(tp2(3000000, s, late_salary=[late]))
    assert r["relief_89"] == 0 and any("voluntary retirement" in w for w in r["warnings"])


# ---- s.23(1), s.24

def rent(**kw): return new2(tp2(2000000, house_properties=[dict(kind="let_out", **kw)]))["income_from_house_property"]


def test_expected_rent():
    assert rent(annual_rent=240000, expected_rent=300000) == 210000
    assert rent(annual_rent=360000, expected_rent=300000) == 252000
    assert rent(annual_rent=240000, expected_rent=300000, vacant_part_of_year=True) == 168000
    assert rent(annual_rent=360000, unrealised_rent=100000, expected_rent=300000) == 210000


@pytest.mark.parametrize("ready, counted", [("2023-05-01", 100000), ("2021-04-01", 100000), ("2021-03-31", 0), ("2025-12-01", 100000)])
def test_interest_before_the_house_was_ready(ready, counted):
    facts = dict(annual_rent=600000, loan_interest=50000, interest_before_completion=500000, completed_on=ready)
    assert rent(**facts) == 420000 - 50000 - counted


def test_interest_before_completion_stays_within_the_limit_for_an_own_house():
    home = dict(kind="self_occupied", loan_interest=150000, interest_before_completion=500000, completed_on="2023-05-01")
    assert old2(tp2(2000000, house_properties=[home]))["income_from_house_property"] == -200000


# ---- s.45(3)

def test_land_given_to_a_firm_is_priced_by_its_books():
    land = dict(kind="land_or_building", given_to_firm=True, bought_on="2023-01-01", sold_on="2025-12-01", sale_price=4000000, cost=1000000)
    r = compute_itr2(tp2(2000000, sales=[land]))
    assert r["new_regime"]["capital_gains"]["sales"][0]["gain"] == 3000000
    ids = [q["id"].split(":")[0] for q in r["questions"]]
    assert "given_to_firm" in ids and "stamp_value" not in ids
    for wrong in (dict(stamp_value=9000000), dict(kind="listed_equity")):
        with pytest.raises(ValidationError):
            tp2(2000000, sales=[land | wrong])


# ---- s.69(2) of the new Act

def bought_back(kind="unlisted_shares", bought="2020-01-01", on="2026-08-01", **kw):
    return dict(kind=kind, bought_back=True, promoter=True, bought_on=bought, sold_on=on, sale_price=1500000, cost=500000, **kw)


def promoter(*sales, **kw): return new2(tp2(1675000, sales=list(sales), **NEXT | kw))


def test_promoter_pays_extra_tax():
    """Slab tax on 16,00,000 is 1,20,000. The gain of 10,00,000: 12.5% and 17.5%."""
    assert promoter(bought_back())["net_tax"] == 436800
    assert promoter(bought_back() | dict(promoter=False))["net_tax"] == 254800
    assert promoter(bought_back("listed_equity", bought="2026-05-01"))["net_tax"] == 436800  # 20% and 10%
    assert promoter(bought_back("listed_equity"))["net_tax"] == round((120000 + 109375 + 175000) * 1.04)


def test_promoter_extra_tax_is_on_what_losses_leave():
    lost = dict(kind="other_asset", bought_on="2020-01-01", sold_on="2026-08-01", sale_price=100000, cost=500000)
    assert promoter(bought_back(), lost)["net_tax"] == 312000  # 6,00,000 at 30% beside 1,20,000


def test_short_term_unlisted_shares_have_no_extra_tax():
    assert promoter(bought_back(bought="2026-05-01"))["net_tax"] == promoter(bought_back(bought="2026-05-01") | dict(promoter=False))["net_tax"]


def test_promoter_extra_tax_counts_for_instalments_only_once_the_gain_arises():
    """All paid on 20 March. After 15 March: interest on the salary's 1,24,800 only: 5.05% with each instalment rounded down to Rs 100."""
    def interest(on):
        return promoter(bought_back(on=on), advance_tax=[dict(paid_on="2027-03-20", amount=436800)])["interest_234C"]
    assert interest("2027-03-20") == 561 + 1683 + 2808 + 1248
    assert interest("2027-03-20") < interest("2026-12-20") < interest("2026-05-20")


@pytest.mark.parametrize("rate, tax", [(10, 104000), (12.5, 130000), (20, 208000), (30, 312000), (40, 312000)])
def test_promoter_with_a_treaty(rate, tax):
    """Gain of 10,00,000 of a non-resident without other income. The Act takes 12.5% and 17.5%, with cess 3,12,000. A treaty's rate of less than 30% covers all of it, with cess but no surcharge."""
    treaty = dict(rate_percent=rate, has_residency_certificate=True)
    r = new2(tp2(salaries=[], residence="non_resident", sales=[bought_back(treaty=treaty)], **NEXT))
    assert r["net_tax"] == tax and any("s.159(4)" in w for w in r["warnings"])


def test_promoter_treaty_needs_the_certificate():
    treaty = dict(rate_percent=10, has_residency_certificate=False)
    assert new2(tp2(salaries=[], residence="non_resident", sales=[bought_back(treaty=treaty)], **NEXT))["net_tax"] == 312000


def test_promoter_under_the_portuguese_civil_code():
    """Slab tax on 16,00,000 is 1,20,000. Half of the gain, 5,00,000, at 12.5% and 17.5%, whoever of the two was the promoter."""
    assert promoter(bought_back(), spouse_income_5a={})["net_tax"] == 280800
    spouse = dict(long_term_112=1000000, promoter_long_term_112=1000000, arisen_on="2026-08-01")
    assert promoter(spouse_income_5a=spouse)["net_tax"] == 280800
    assert promoter(spouse_income_5a=spouse | dict(promoter_long_term_112=0))["net_tax"] == 189800
    assert any("other half" in w for w in promoter(spouse_income_5a=spouse)["warnings"])


def test_promoters_were_not_taxed_more_before_april_2026():
    sale = bought_back(on="2025-08-01")
    assert new2(tp2(1675000, sales=[sale]))["net_tax"] == new2(tp2(1675000, sales=[sale | dict(promoter=False)]))["net_tax"]


@pytest.mark.parametrize("compute, person", [(compute_itr1, tp), (compute_itr2, tp2)])
def test_an_earlier_tax_that_falls_with_the_arrears_is_asked_about(compute, person):
    def asked(**kw):
        year = dict(amount=100, total_income=500000) | kw
        r = compute(person(1500000, late_salary=[dict(kind="arrears", amount=100, earlier_years=[year])]))
        assert not any("/" in w.split("Rs ")[1].split(".")[0] for w in r["old_regime"]["warnings"] if w.startswith("Relief u/s 89"))  # whole rupees
        return any(q["id"].startswith("earlier_tax_falls") for q in r["doubts"])
    assert asked(tax=900000, tax_with_addition=0)
    assert not asked(tax=12500, tax_with_addition=12521) and not asked(tax=0, tax_with_addition=0)
