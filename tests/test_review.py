"""Questions for missing facts, and warnings on figures that look wrong. None of them may change the tax."""
import random
from datetime import date

import pytest
from pydantic import ValidationError

from prosperr import original
from prosperr.engine import compute_itr1, compute_itr2, compute_revised_return, compute_special_return, compute_updated_return
from prosperr.models import RevisedReturn, SpecialReturn, UpdatedReturn
from tests.helpers import finish, tp, tp2
from tests.test_consistency import MAKERS

SALARY = dict(employer_category="other", hra_received=0, employer_nps_80ccd2=0, exempt_allowances_both_regimes=0, professional_tax=0,
              other_exempt_allowances_old_regime_only=0)
NO_DEDUCTIONS = dict(section_80c=0, section_80ccd1b=0, section_80d_self_family=0, section_80d_parents=0, section_80e=0, donations_80g_50_with_limit=0,
                     section_80dd="none", section_80u="none", section_80ddb=0)
ITR1 = dict(income_year="2025-26", resident_ordinarily=True, has_foreign_assets_or_income=False, is_company_director=False, held_unlisted_shares=False, has_business_income=False,
            has_other_capital_gains_or_losses=False, has_brought_forward_loss=False, has_lottery_or_other_special_rate_income=False,
            has_section_5a_or_89a_income=False, has_tds_194n_or_deferred_esop_tax=False, has_income_with_tds_in_another_name=False, ltcg_112a=0, agricultural_income=0,
            house_properties=[], other_sources=dict(savings_interest=0, deposit_interest=0, dividend=0, family_pension=0, other=0),
            deductions=NO_DEDUCTIONS, tds_tcs=97500, advance_tax=[], self_assessment_tax=[])
ITR2 = dict(income_year="2025-26", residence="resident", has_business_income=False, sales=[], crypto_sales=[], losses_brought_forward=[], minimum_tax_credits=[], income_of_others=[], agricultural_income=0,
            disclosures=dict(director_in_company=False, held_unlisted_shares=False, has_foreign_assets=False), house_properties=[],
            other_sources=dict(savings_interest=0, deposit_interest=0, dividend=0, family_pension=0, other=0, gifts=[], flat_rate_income=[]),
            deductions=NO_DEDUCTIONS, tds_tcs=97500, advance_tax=[], self_assessment_tax=[])
FORM16 = dict(gross_salary=1500000, **SALARY)
HOME = dict(kind="self_occupied", loan_interest=0, repairs_or_pre_1999_loan=False)
LAND = dict(kind="land_or_building", bought_on="2015-05-01", sold_on="2025-09-01", sale_price=5000000, cost=3000000, stamp_value=5000000, reinvestments=[],
            previous_owner_bought_on=None)
OLD_SHARE = dict(kind="listed_equity", bought_on="2010-05-01", sold_on="2025-09-01", sale_price=5000000, cost=300000, fair_value_2018=2500000,
                 reinvestments=[], previous_owner_bought_on=None)


def one(salary=None, deductions=None, **kw):
    """A complete ITR-1 person, with the changes."""
    return tp(1500000, SALARY | (salary or {}), **(ITR1 | dict(deductions=NO_DEDUCTIONS | (deductions or {})) | kw))


def two(salary=None, deductions=None, **kw):
    return tp2(1500000, SALARY | (salary or {}), **(ITR2 | dict(deductions=NO_DEDUCTIONS | (deductions or {})) | kw))


def ids(result):
    """What is still open, without the marks and the final approval."""
    return {x["id"].rpartition("-")[0] for x in result["questions"] + result["doubts"]} - {"approve"}


def confirm(compute, t, *names):
    """The same person after the user has said that these are right."""
    r = compute(t)
    return t.model_copy(update={"confirmed": [*t.confirmed, *(x["id"] for x in r["questions"] + r["doubts"] if x["id"].rpartition("-")[0] in names)]})


def asked(t): return ids((compute_itr2 if hasattr(t, "sales") else compute_itr1)(t))


def test_complete_facts_give_a_final_result():
    for r in (finish(compute_itr1, one()), finish(compute_itr2, two())):
        assert (r["final"], r["questions"], r["doubts"], r["new_regime"]["net_tax"]) == (True, [], [], 97500)


def test_bare_facts_give_a_draft_with_questions():
    r = compute_itr1(tp(1500000))
    assert not r["final"] and r["new_regime"]["net_tax"] == 97500
    assert ids(r) == {"year", "residence", "form", "other_income", "house", "exempt_income", "tax_paid", "deductions", "hra:1", "form_16:1"}
    assert asked(tp2(1500000)) == {"year", "residence", "business", "disclosures", "other_income", "house", "sales", "special_income", "losses", "farm_income",
                                   "tax_paid", "deductions", "hra:1", "form_16:1"}


def test_only_the_missing_facts_are_asked():
    t = {k: v for k, v in ITR1.items() if k != "is_company_director"}
    r = compute_itr1(tp(1500000, SALARY, **t))
    assert [q["fields"] for q in r["questions"]] == [["is_company_director"]]


def test_a_confirmed_id_is_not_asked_again():
    t = one(salaries=[FORM16, FORM16])
    assert asked(t) == {"repeated_salaries", "tds_low"}
    finish(compute_itr1, confirm(compute_itr1, t, "repeated_salaries", "tds_low"))


def test_a_confirmation_ends_when_its_figures_change():
    t = confirm(compute_itr2, two(sales=[LAND | dict(stamp_value=0)]), "stamp_value:1", "tds_low")
    assert asked(t) == set()
    other_plot = t.model_copy(update={"sales": two(sales=[LAND | dict(stamp_value=0, sale_price=9000000)]).sales})
    r = compute_itr2(other_plot)
    assert "stamp_value:1" in ids(r) and "figures have changed" in r["questions"][0]["why"]
    more_salary = t.model_copy(update={"salaries": two(salaries=[FORM16 | dict(gross_salary=15000000)]).salaries})
    assert asked(more_salary) == {"tds_low"}
    assert asked(two(sales=[LAND | dict(stamp_value=0)], confirmed=["stamp_value:1"])) >= {"stamp_value:1"}  # an id without its mark


def test_approval_covers_every_figure():
    t = one()
    approved = finish(compute_itr1, t)
    assert any("company director" in x for x in approved["facts"]["taken_as_no_or_zero"])
    t = t.model_copy(update={"confirmed": [compute_itr1(t)["questions"][0]["id"]]})
    assert compute_itr1(t)["final"]
    for change in (dict(tds_tcs=97501), dict(ltcg_112a=1), dict(agricultural_income=1)):
        assert not compute_itr1(t.model_copy(update=change))["final"]


def test_facts_show_what_was_assumed():
    r = compute_itr2(two())
    assert "status individual (assumed, not stated)" in r["facts"]["entered"][0] and "residence resident" in r["facts"]["entered"][0]
    assert r["facts"]["entered"][1] == "Salary 1: employer category other, gross salary Rs 15,00,000"
    late = compute_itr1(one(filing_date="2026-12-22"))["facts"]["taken_as_no_or_zero"]
    assert not any(x.startswith("Deductions") for x in late)  # the old regime cannot be used, so they do not matter


def test_passed_filing_date(monkeypatch):
    monkeypatch.setattr("prosperr.review.doubts.today", lambda: date(2026, 12, 22))
    assert asked(one(filing_date="2026-07-31")) == {"already_filed"} and not asked(one(filing_date="2026-12-22"))
    rev = RevisedReturn(filing_date="2026-12-01", original_regime="new", refund_received=0, assessment_completed=False)
    assert ids(compute_revised_return(one(), rev)) == {"already_filed"}


def test_deductions_are_asked_only_if_the_old_regime_can_win():
    for change in (dict(filing_date="2026-12-22"), dict(salaries=[dict(gross_salary=1200000)])):  # belated; no tax in the new regime
        assert not asked(tp(1500000, **({k: v for k, v in ITR1.items() if k != "deductions"} | change))) & {"deductions", "hra:1"}


def test_a_refused_return_gives_the_reason_and_no_questions():
    r = compute_itr1(one(has_foreign_assets_or_income=True))
    assert (r["final"], ids(r), r["issues"]) == (False, set(), ["Foreign assets or income: use ITR-2"])


@pytest.mark.parametrize("change, expected", [
    (dict(salaries=[FORM16, FORM16], tds_tcs=475800), "repeated_salaries"),
    (dict(house_properties=[HOME | dict(loan_interest=150000)] * 2), "repeated_house_properties"),
    (dict(advance_tax=[dict(paid_on="2025-12-10", amount=20000)] * 2), "repeated_advance_tax"),
    (dict(date_of_birth="2012-06-15"), "age"),
    (dict(tds_tcs=750000), "tds_high"),
    (dict(tds_tcs=0), "tds_low"),
    (dict(salaries=[FORM16 | dict(gross_salary=4000000)]), "tds_low"),  # a mistyped salary
    (dict(salaries=[FORM16 | dict(basic_plus_da=1450000, employer_nps_80ccd2=140000)]), "nps_in_salary:1"),
    (dict(salaries=[FORM16 | dict(other_exempt_allowances_old_regime_only=500000)]), "allowances:1"),
    (dict(salaries=[FORM16 | dict(professional_tax=25000)]), "professional_tax:1"),
    (dict(salaries=[FORM16 | dict(basic_plus_da=700000, hra_received=300000, rent_paid=360000, metro=True)], house_properties=[HOME]), "rent_and_own_home:1"),
    (dict(deductions=dict(rent_paid_80gg=120000), house_properties=[HOME]), "80gg_and_own_home"),
    (dict(salaries=[FORM16 | dict(exempt_allowances_both_regimes=600000)]), "exempt_salary:1"),
    (dict(salaries=[FORM16 | dict(basic_plus_da=700000, hra_received=300000)]), "rent:1"),
    (dict(salaries=[FORM16 | dict(basic_plus_da=700000, hra_received=300000, rent_paid=360000)]), "city:1"),
    (dict(house_properties=[dict(kind="self_occupied", loan_interest=150000)]), "home_loan_use:1"),
    (dict(house_properties=[dict(kind="self_occupied")]), "home_loan_interest:1"),
    (dict(house_properties=[dict(kind="let_out", annual_rent=360000)]), "let_out_house:1"),
    (dict(salaries=[FORM16, FORM16 | dict(basic_plus_da=700000)]), "repeated_salaries"),  # one detail differs
    (dict(salaries=[FORM16 | dict(employer_nps_80ccd2=100000)]), "basic_pay:1"),
    (dict(salaries=[{k: v for k, v in FORM16.items() if k != "professional_tax"}]), "form_16:1"),
    (dict(other_sources=ITR1["other_sources"] | dict(deposit_interest=80000, other=80000)), "repeated_income"),
    (dict(house_properties=[HOME | dict(loan_interest=350000)], deductions=dict(section_80eea=150000)), "home_loan"),
    (dict(deductions=dict(section_80eeb=50000)), "vehicle_loan"),
    (dict(deductions=dict(section_80d_parents=40000)), "parents_age"),
    (dict(deductions=dict(section_80d_self_family=40000)), "spouse_age"),
    (dict(deductions=dict(section_80ddb=80000)), "patient_age"),
])
def test_doubtful_itr1_entries(change, expected):
    assert expected in asked(one(**change))


@pytest.mark.parametrize("sale, expected", [
    (LAND | dict(stamp_value=0), {"stamp_value:1"}),
    ({k: v for k, v in LAND.items() if k != "reinvestments"}, {"reinvestment"}),
    ({k: v for k, v in LAND.items() if k != "previous_owner_bought_on"}, {"inherited"}),
    (LAND | dict(cost=30000000), {"cost_high:1"}),
    (LAND | dict(stamp_value=50000000), {"stamp_value_high:1"}),
    (dict(kind="listed_equity", term="short", sale_price=200000, cost=1100000), {"cost_high:1"}),
    (LAND | dict(bought_on="1995-05-01"), {"value_2001:1"}),
    (dict(kind="unlisted_shares", bought_on="2015-05-01", sold_on="2025-09-01", sale_price=500000, cost=300000,
          reinvestments=[], previous_owner_bought_on=None), {"fair_value:1"}),
    ({k: v for k, v in OLD_SHARE.items() if k != "fair_value_2018"}, {"price_2018:1"}),
    (dict(kind="listed_equity", term="long", sale_price=2000000, cost=1600000), {"price_2018:1"}),
    (dict(kind="listed_equity", term="long", sale_price=2000000, cost=1600000, fair_value_2018=1100000), {"price_2018_total:1"}),
    (OLD_SHARE | dict(fair_value_2018=2500), {"price_2018_low:1"}),
    (dict(kind="listed_equity", term="short", sale_price=200000), {"cost:1"}),
    (LAND, set()), (OLD_SHARE, set()),
])
def test_doubtful_sales(sale, expected):
    assert asked(two(sales=[sale], tds_tcs=500000)) == expected


FUND = dict(kind="debt_fund_or_unlisted_bond", bought_on="2021-01-01", sold_on="2025-09-01", sale_price=1500000, cost=1000000, reinvestments=[],
            previous_owner_bought_on=None)
OLD_HOUSE = LAND | dict(residential_house=True, sale_price=9000000, stamp_value=9000000)


def new_house(*new, **kw):
    """What is asked about the new assets bought with the money from a house."""
    return asked(two(sales=[OLD_HOUSE | dict(reinvestments=list(new))], tds_tcs=1000000, **kw))


def test_debt_fund_from_before_april_2023():
    assert asked(two(sales=[FUND])) == {"old_debt_fund:1"}
    assert asked(two(sales=[FUND | dict(bought_on="2023-04-01")])) == set()


def test_doubtful_new_house():
    paid, paid_later = dict(section="54", spent=2000000, bought_on="2025-10-01"), dict(section="54", spent=2000000, bought_on="2026-07-25")
    deposit, late = dict(section="54", deposited=2000000), dict(filing_date="2026-12-20")
    assert new_house(paid) == new_house(deposit) == new_house(paid_later, filing_date="2026-07-25") == set()
    assert new_house(paid_later) == {"new_asset_after_return:1"}
    assert new_house(deposit, **late) == {"late_deposit:1"} and new_house(paid, **late) == set()
    assert new_house(paid, paid | dict(bought_on="2026-02-01")) == {"two_new_houses:1"}
    assert new_house(paid | dict(two_houses=True), paid | dict(bought_on="2026-02-01", two_houses=True)) == set()


def test_same_new_house_for_two_sales():
    sold = OLD_HOUSE | dict(reinvestments=[dict(section="54", spent=2000000, bought_on="2025-10-01")])
    assert asked(two(sales=[sold, sold | dict(cost=2500000)], tds_tcs=1000000)) == {"same_new_asset"}


def test_same_sale_twice_and_crypto_without_cost():
    assert asked(two(sales=[LAND, LAND], tds_tcs=500000)) == {"repeated_sales"}
    assert asked(two(crypto_sales=[dict(sale_price=100000)])) == {"crypto_cost:1"}
    assert asked(two(crypto_sales=[dict(sale_price=100000, cost=900000)])) == {"crypto_cost_high:1"}


def test_deductions_not_mentioned_are_asked():
    r = compute_itr1(tp(1500000, SALARY, **ITR1 | dict(deductions=dict(section_80c=150000))))
    assert ids(r) == {"deductions"} and "own NPS" in r["questions"][0]["ask"] and "80C)" not in r["questions"][0]["ask"]


def test_foreign_assets_lead_to_foreign_income():
    assert asked(two(disclosures=ITR2["disclosures"] | dict(has_foreign_assets=True))) == {"foreign_income"}


def test_foreign_tax_relief_needs_the_income_in_the_return():
    abroad = dict(country="USA", income=900000, tax_paid=300000, treaty_country=True)
    here = dict(foreign_income=[abroad], disclosures=ITR2["disclosures"] | dict(has_foreign_assets=True))
    assert asked(two(**here)) == {"foreign_income_missing"}
    assert asked(two(**here, other_sources=ITR2["other_sources"] | dict(other=900000), tds_tcs=300000)) == set()
    assert asked(two(**here | dict(foreign_income=[abroad | dict(kind="long_term_112")]))) == {"foreign_gain_missing:long_term_112"}


def test_a_family_is_not_asked_personal_questions():
    r = compute_itr2(tp2(0, salaries=[], status="huf", other_sources=dict(other=1500000)))
    assert not ids(r) & {"salary", "hra:1", "age"} and "disclosures.director_in_company" not in sum((q["fields"] for q in r["questions"]), [])


# --- Limits that are now applied -------------------------------------------------

def retired(category, exempt, **pay):
    """New regime tax on a salary of 70 lakh, with that much entered as exempt."""
    s = SALARY | dict(gross_salary=7000000, employer_category=category, exempt_allowances_both_regimes=exempt, retirement_pay=pay)
    return compute_itr2(two(salaries=[s], tds_tcs=1200000))


def test_retirement_payments_stop_at_their_limits():
    r = retired("other", 6000000, gratuity=6000000)["new_regime"]  # 70 lakh less 20 lakh: s.10(10)(iii)
    assert r["salary"]["other_exempt_allowances"] == 2000000 and "Rs 4000000 is taxed" in r["warnings"][0]
    assert retired("psu", 3000000, leave_encashment=3000000)["new_regime"]["salary"]["other_exempt_allowances"] == 2500000
    assert retired("state_government", 700000, voluntary_retirement=700000)["new_regime"]["salary"]["other_exempt_allowances"] == 500000
    assert not ids(retired("other", 4500000, gratuity=2000000, leave_encashment=2500000))


def test_government_and_pensioners_are_asked_instead():
    for category, expected in (("central_government", "government_gratuity:1"), ("pensioner", "pensioner_employer:1")):
        r = retired(category, 3000000, gratuity=3000000)
        assert r["new_regime"]["salary"]["other_exempt_allowances"] == 3000000 and expected in ids(r)
    assert {"retrenchment:1"} == ids(retired("other", 600000, retrenchment=600000))


def test_one_limit_covers_two_employers():
    s = dict(gross_salary=2500000, employer_category="other", hra_received=0, exempt_allowances_both_regimes=1500000, retirement_pay=dict(gratuity=1500000))
    assert compute_itr2(two(salaries=[s, s | dict(gross_salary=2600000)]))["new_regime"]["salary"]["other_exempt_allowances"] == 2000000


def test_exemption_of_earlier_years_uses_up_the_limit():
    r = retired("other", 1500000, gratuity=1500000, gratuity_exempt_earlier=1200000)["new_regime"]  # s.10(10), second proviso: 8 lakh left
    assert r["salary"]["other_exempt_allowances"] == 800000


def test_retirement_pay_is_part_of_the_exempt_amount():
    with pytest.raises(ValidationError): retired("other", 100000, gratuity=200000)


GOOD_LOAN = dict(sanctioned_on="2020-06-01", loan_amount=4000000, house_value=4500000, owned_a_house_then=False)


@pytest.mark.parametrize("change, allowed", [
    ({}, True), (dict(sanctioned_on="2019-03-31"), False), (dict(sanctioned_on="2022-04-01"), False), (dict(house_value=4500001), False),
    (dict(owned_a_house_then=True), False)])
def test_80eea_conditions(change, allowed):
    r = compute_itr1(one(house_properties=[HOME | dict(loan_interest=350000)], deductions=dict(section_80eea=150000, home_loan=GOOD_LOAN | change)))
    old = r["old_regime"]
    assert old["deductions_chapter_via"].get("80EEA", 0) == (150000 if allowed else 0)
    assert old["net_tax"] == (148200 if allowed else 195000)
    assert any("80EEA not allowed" in w for w in old["warnings"]) is not allowed and "home_loan" not in ids(r)


@pytest.mark.parametrize("change, allowed", [
    ({}, True), (dict(loan_amount=3500001), False), (dict(house_value=5000001), False), (dict(sanctioned_on="2017-04-01"), False)])
def test_80ee_conditions(change, allowed):
    loan = dict(sanctioned_on="2016-06-01", loan_amount=3500000, house_value=5000000, owned_a_house_then=False) | change
    r = compute_itr1(one(house_properties=[HOME | dict(loan_interest=350000)], deductions=dict(section_80ee=50000, home_loan=loan)))
    assert ("80EE" in r["old_regime"]["deductions_chapter_via"]) is allowed


def test_80eeb_needs_a_loan_in_the_period():
    for day, allowed in (("2023-03-31", True), ("2023-04-01", False)):
        r = compute_itr1(one(deductions=dict(section_80eeb=50000, vehicle_loan_sanctioned_on=day)))
        assert ("80EEB" in r["old_regime"]["deductions_chapter_via"]) is allowed


# --- Other kinds of return -------------------------------------------------------

def test_other_returns_ask_their_own_questions():
    rev = dict(filing_date="2026-12-22", original_regime="new")
    assert ids(compute_revised_return(one(), RevisedReturn(**rev))) == {"refund_received", "assessment"}
    finish(lambda t: compute_revised_return(t, RevisedReturn(**rev, refund_received=0, assessment_completed=False)), one())
    special = dict(filed_under="139(9)", filing_date="2026-12-22", notice_or_order_date="2026-12-10", reply_by="2026-12-25", earlier_regime="new")
    assert ids(compute_special_return(one(), SpecialReturn(**special))) == {"refund_received"}
    late = one(filing_date="2027-05-10", tds_tcs=60000)
    r = compute_updated_return(late, UpdatedReturn(filing_date="2027-05-10"))
    assert r["eligible"] and ids(r) == {"itr_u_bars"}
    earlier = dict(filing_date="2026-07-20", regime="new", net_tax=60000)
    assert ids(compute_updated_return(one(tds_tcs=60000), UpdatedReturn(filing_date="2027-05-10", earlier_return=earlier))) == {"itr_u_bars", "earlier_return"}


# --- The review never changes a figure ---------------------------------------------

@pytest.mark.parametrize("kind", MAKERS)
def test_review_adds_questions_and_changes_nothing(kind):
    rng = random.Random(f"review {kind}")
    for _ in range(40):
        t = MAKERS[kind](rng)
        itr2 = hasattr(t, "sales")
        plain, r = (original.compute_itr2, original.compute_itr1)[not itr2](t), (compute_itr2 if itr2 else compute_itr1)(t)
        assert {k: v for k, v in r.items() if k not in ("income_year", "final", "questions", "doubts", "facts")} == plain
        asks = r["questions"] + r["doubts"]
        assert len({x["id"] for x in asks}) == len(asks) and all(x["ask"].endswith(("?", ".")) and x["why"] for x in asks)
        done = (compute_itr2 if itr2 else compute_itr1)(t := t.model_copy(update={"confirmed": [x["id"] for x in asks]}))
        assert not ids(done)
        if done["eligible"]:
            assert done["final"] or finish(compute_itr2 if itr2 else compute_itr1, t)
