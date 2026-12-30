"""Income of April 2026 to March 2027, under the Income-tax Act, 2025. Each tax here is worked out by hand from that Act.
The department had published no utility for this year by 29 Dec 2026, so its formulas for the year before are used where the law is the same."""
import random
import shutil

import pytest
from pydantic import ValidationError

from prosperr.engine import compute_itr1, compute_itr2, compute_revised_return, compute_updated_return
from prosperr.models import EarlierReturn, RevisedReturn, UpdatedReturn
from tests.helpers import tp, tp2
from tests.invented_gains import with_gains, with_minimum_tax
from tests.next_year import both_years
from tests.official_utility import offline, offline_itr1, offline_itr2
from tests.test_consistency import MAKERS

NEXT = dict(income_year="2026-27", filing_date="2027-07-20")
SHARE = dict(kind="listed_equity", sold_on="2026-09-01", sale_price=1000000, cost=600000)
AMOUNTS = ("gross_total_income", "total_deductions", "total_income", "tax_at_slab_rates", "rebate_87A", "tax_after_rebate", "surcharge", "cess", "minimum_tax", "net_tax",
           "interest_234A", "interest_234B", "interest_234C", "fee_234F", "tax_payable", "refund")


def one(gross=0, salary=None, **kw): return compute_itr1(tp(gross, salary, **NEXT | kw))
def two(gross=0, salary=None, **kw): return compute_itr2(tp2(gross, salary, **NEXT | kw))
def said(result) -> str: return str(result["new_regime"]["warnings"] + result["old_regime"]["warnings"])


@pytest.mark.parametrize("kind, spent, new, before", [("disability", 20000, 20000, 75000), ("disability", 75001, 75000, 75000), ("severe", 90000, 90000, 125000), ("severe", 200000, 125000, 125000), ("none", 20000, 0, 0)])
def test_care_of_a_dependant_is_deducted_as_spent(kind, spent, new, before):
    facts = dict(salary={"gross_salary": 1500000}, deductions=dict(section_80dd=kind, section_80dd_spent=spent, section_80u="disability"))
    assert one(**facts)["old_regime"]["deductions_chapter_via"]["total_allowed"] == new + 75000  # s.127 "up to Rs 75000"; s.154 "a deduction of Rs 75000"
    assert compute_itr1(tp(**facts))["old_regime"]["deductions_chapter_via"]["total_allowed"] == before + 75000


def test_the_result_names_its_year_and_act():
    r = one(1500000)
    assert (r["income_year"], r["tax_year"], "assessment_year" in r) == ("2026-27", "2026-27", False)
    assert compute_itr1(tp(1500000))["assessment_year"] == "2026-27" and "tax_year" not in compute_itr1(tp(1500000))


def test_salary_tax_by_hand():
    # 15,75,000 less 75,000 is 15,00,000: 20,000 + 40,000 + 45,000 = 1,05,000, and cess 4,200. Old: 12,500 + 1,00,000 + 30% of 5,25,000 = 2,70,000, and cess 10,800.
    r = one(1575000)
    assert (r["new_regime"]["net_tax"], r["old_regime"]["net_tax"]) == (109200, 280800)
    assert one(1275000)["new_regime"]["net_tax"] == 0  # s.156(2): 12,00,000 after the standard deduction
    assert one(1285000)["new_regime"]["net_tax"] == 10400  # 10,000 above it, so the tax is 10,000 and cess 400


def test_family_pension_deduction_is_higher_in_the_new_regime():
    r = one(salaries=[], other_sources=dict(family_pension=300000, deposit_interest=1500000))  # s.93(1)(d): 25,000, or 15,000 in the old regime
    assert (r["new_regime"]["total_income"], r["old_regime"]["total_income"]) == (1775000, 1785000)


def test_interest_is_not_deducted_from_dividends():
    t = dict(other_sources=dict(dividend=100000, interest_paid_to_earn_dividend=15000))
    assert two(1000000, **t)["old_regime"]["other_sources"]["income_from_other_sources"] == 100000 and "93(2)" in said(two(1000000, **t))
    assert compute_itr2(tp2(1000000, **t))["old_regime"]["other_sources"]["income_from_other_sources"] == 85000


def test_entertainment_allowance_is_taxed():
    pay = dict(employer_category="central_government", basic_plus_da=600000, entertainment_allowance=5000)
    assert one(1000000, pay)["old_regime"]["total_income"] == 950000 and "Entertainment allowance not deducted" in said(one(1000000, pay))
    assert compute_itr1(tp(1000000, pay))["old_regime"]["total_income"] == 945000


def test_unexplained_income_is_taxed_at_30_percent():
    # s.195: 3,00,000 on 10,00,000, surcharge of 25% 75,000, cess 15,000
    assert two(other_sources=dict(flat_rate_income=[dict(kind="unexplained", amount=1000000)]))["new_regime"]["net_tax"] == 390000


def test_a_buy_back_is_a_capital_gain():
    # s.69: 10,00,000 less 6,00,000. Held over a year: 12.5% of 4,00,000 less 1,25,000 is 34,375, and cess 1,375. The salary uses up the exemption.
    sale = SHARE | dict(bought_on="2024-05-01", bought_back=True)
    r = two(2475000, sales=[sale])["new_regime"]
    assert r["net_tax"] - two(2475000)["new_regime"]["net_tax"] == 35750
    more = two(2475000, sales=[sale | dict(promoter=True)])["new_regime"]  # s.69(2): 17.5% of 4,00,000, and cess
    assert more["net_tax"] - r["net_tax"] == 72800
    refused = two(2475000, sales=[sale | dict(promoter=True, treaty=dict(rate_percent=10, has_residency_certificate=True))], residence="non_resident")
    assert not refused["eligible"] and any("promoter" in i for i in refused["issues"])
    before = compute_itr2(tp2(2475000, sales=[sale | dict(sold_on="2025-09-01")]))["new_regime"]
    assert before["other_sources"]["income_from_other_sources"] == 1000000  # dividend, with the cost as a capital loss


def test_old_land_uses_the_new_index():
    # Bought in 2010-11 (167) for 20,00,000 and sold for 60,00,000: 12.5% of 40,00,000 is 5,00,000. Indexed cost 20,00,000 x 384/167 = 45,98,802: 20% of 14,01,198 is 2,80,240.
    land = dict(kind="land_or_building", bought_on="2010-06-01", sold_on="2026-09-01", sale_price=6000000, cost=2000000)
    assert two(2475000, sales=[land])["new_regime"]["capital_gains"]["tax_on_old_land_ignored"] == 500000 - 280240


def test_the_question_on_rent_names_eight_cities():
    asked = str(one(1500000, dict(hra_received=200000, rent_paid=300000, basic_plus_da=600000)))
    assert all(city in asked for city in ("Mumbai", "Hyderabad", "Pune", "Ahmedabad", "Bengaluru"))
    assert "Bengaluru" not in str(compute_itr1(tp(1500000, dict(hra_received=200000, rent_paid=300000, basic_plus_da=600000))))


def test_late_return_and_interest_by_hand():
    # Tax 1,09,200 unpaid. Filed 10 Sep 2027: s.423 for 2 months (Aug, Sep), s.424 for 6 (Apr to Sep), fee 5,000.
    # s.425 on 1,09,200: 16,300 x 3 (16,380), 49,100 x 3 (49,140), 81,900 x 3, 1,09,200 x 1, at 1%.
    r = one(1575000, filing_date="2027-09-10")["new_regime"]
    assert (r["interest_234A"], r["interest_234B"], r["fee_234F"]) == (1092 * 2, 1092 * 6, 5000)
    assert r["interest_234C"] == 163 * 3 + 491 * 3 + 819 * 3 + 1092


def test_an_instalment_paid_a_day_late_is_late():
    def interest(day): return one(1575000, advance_tax=[dict(paid_on=day, amount=109200)])["new_regime"]["interest_234C"]
    assert (interest("2026-06-15"), interest("2026-06-16")) == (0, 163 * 3)  # 15 Jun 2026 is a Monday


def test_revised_and_updated_returns():
    def revised(day): return compute_revised_return(tp(1575000, **NEXT), RevisedReturn(filing_date=day, original_regime="new"))
    assert not revised("2028-04-01")["eligible"] and revised("2028-03-31")["eligible"]
    fee = [next(v for k, v in _figures(revised(day)).items() if "234I" in k or "234_I" in k) for day in ("2027-12-31", "2028-03-31")]
    assert fee == [0, 5000]  # s.428(b)
    def updated(day): return compute_updated_return(tp(1575000, **NEXT | dict(filing_date=day)), UpdatedReturn(filing_date=day))
    assert not updated("2027-12-31")["eligible"] and updated("2028-06-01")["eligible"]
    earlier = EarlierReturn(filing_date="2027-07-20", regime="new", net_tax=100000)
    late = compute_updated_return(tp(1575000, tds_tcs=100000, **NEXT), UpdatedReturn(filing_date="2032-04-01", earlier_return=earlier))
    assert not late["eligible"]  # 48 months end on 31 Mar 2032


def _figures(x, name="") -> dict:
    """Every amount in a result, by name."""
    if isinstance(x, dict):
        return {k: v for n, y in x.items() for k, v in _figures(y, n).items()}
    return {name: x} if isinstance(x, int) and not isinstance(x, bool) else {}


def test_years_are_never_mixed():
    with pytest.raises(ValidationError):  # a sale of the year before
        tp2(0, sales=[SHARE | dict(sold_on="2025-09-01", bought_on="2020-01-01")], **NEXT)
    with pytest.raises(ValidationError):  # and one of the year after
        tp2(0, sales=[SHARE | dict(bought_on="2020-01-01")])
    assert any(q["id"].startswith("year") for q in compute_itr1(tp(1500000))["questions"])
    assert not any(q["id"].startswith("year") for q in one(1500000)["questions"])
    a, b = compute_itr1(tp(1575000)), one(1575000)
    assert compute_itr1(tp(1575000)) == a and one(1575000) == b  # one year leaves nothing behind for the other


def test_approvals_from_before_there_was_a_choice_still_hold():
    without, with_year = (compute_itr1(tp(1500000, **more))["questions"] for more in ({}, dict(income_year="2025-26")))
    assert {q["id"] for q in with_year} == {q["id"] for q in without if not q["id"].startswith("year")}


@pytest.mark.parametrize("kind", MAKERS)
def test_same_law_gives_the_same_tax(kind):
    """Anyone the changes do not touch pays the same as a year before, interest and fees included."""
    rng, compared = random.Random(f"next year {kind}"), 0
    for _ in range(150):
        t = MAKERS[kind](rng)
        before, after = both_years(t)
        if before.other_sources.family_pension > 45000 or getattr(before.other_sources, "flat_rate_income", None):
            continue  # changed: the pension deduction, and losses against winnings
        compute = compute_itr2 if hasattr(t, "sales") else compute_itr1
        a, b = compute(before), compute(after)
        for regime in ("new_regime", "old_regime"):
            if a["eligible"] and "net_tax" in a[regime]:
                assert {k: a[regime].get(k) for k in AMOUNTS} == {k: b[regime].get(k) for k in AMOUNTS}, before.model_dump_json(exclude_defaults=True)
                compared += 1
    assert compared > 80


@pytest.mark.skipif(not shutil.which("node"), reason="needs Node to run the utility's formulas")
@pytest.mark.usefixtures("portal")
@pytest.mark.parametrize("make, form, compute", [(MAKERS["itr1"], offline_itr1, compute_itr1), (with_gains, offline_itr2, compute_itr2), (with_minimum_tax, offline_itr2, compute_itr2)])
def test_the_departments_formulas_where_the_law_is_the_same(make, form, compute):
    """The utility gets the client as of 2025-26. The engine works out the same client a year later, by the new rules."""
    rng, cases = random.Random("next year utility"), []
    for _ in range(150):
        before, after = both_years(make(rng))
        a, b = compute(before), compute(after)
        if form is offline_itr1:
            if "1965-04-02" <= str(before.date_of_birth) <= "1966-04-01" or before.deductions.section_80cch or before.deductions.section_80cch_government:
                continue  # known differences: test_offline_utility.py
        cases += [(before, a[g], b[g]) for g in ("new_regime", "old_regime") if "net_tax" in a[g] and not any("ITR-2" in x for x in a[g]["issues"])]
    whole = 0
    for (t, a, b), u in zip(cases, offline.run([form.case(t, a, *([True] if form is offline_itr2 else [])) for t, a, _ in cases])):
        known = offline_itr2.known(t, a) if form is offline_itr2 else ()
        found = {line: x for line, x in form.differences(b, u).items() if line not in known}
        assert not found, (found, t.model_dump_json(exclude_defaults=True))
        whole += not known
    assert whole > 100


def test_earlier_minimum_tax_credit_is_used_in_the_new_regime_too():
    facts = dict(minimum_tax_credits=[dict(assessment_year="2025-26", amount=500000)], other_sources={"other": 3000000})
    r = two(**facts)["new_regime"]
    # Slabs: 3,00,000 up to Rs 24 lakh and 30% of Rs 6 lakh = 4,80,000. Minimum tax: 18.5% of Rs 30 lakh = 5,55,000, so there is no room
    assert r["minimum_tax_credit_used"] == 0
    r = two(**facts | {"other_sources": {"other": 5000000}})["new_regime"]
    assert r["tax_at_slab_rates"] == 1080000 and r["minimum_tax_credit_used"] == (1080000 - 925000) * 104 // 100 and "s.206(2)(i)" in said({"new_regime": r, "old_regime": r})
    assert compute_itr2(tp2(**facts | {"other_sources": {"other": 5000000}}))["new_regime"]["minimum_tax_credit_used"] == 0


@pytest.mark.parametrize("year, under_2013_act, taxed", [("2026-27", False, 200000), ("2026-27", True, 0), ("2025-26", True, 200000)])
def test_interest_on_an_award_for_land(year, under_2013_act, taxed):
    sources = dict(compensation_interest=400000, compensation_under_2013_act=under_2013_act)
    r = (two if year == "2026-27" else lambda **kw: compute_itr2(tp2(**kw)))(other_sources=sources)["new_regime"]
    assert r["other_sources"]["income_from_other_sources"] == taxed
