"""ITR-4: figures worked out by hand from s.44AD, 44ADA, 44AE and Rule 12(1)(ca)."""
import pytest

from prosperr.engine import compute_itr1, compute_itr3, compute_itr4, compute_revised_return, compute_updated_return
from prosperr.itr3.models import Itr3Taxpayer
from prosperr.itr4 import must_file_for_receipts
from prosperr.models import RevisedReturn, UpdatedReturn
from tests.business_helpers import NEXT, issues4, new4, old4, small, t4, warned
from tests.helpers import tp


def ad(*businesses, **kw): return {"presumptive": {"businesses": list(businesses), **kw}}
def ada(receipts, cash=0, **kw): return {"presumptive": {"professions": [{"name": "doctor", "receipts": receipts, "received_in_cash": cash, **kw}]}}
def lorry(kg=16000, months=12, mark="a", **kw): return {"registration": mark, "gross_weight_kg": kg, "months_owned": months, **kw}


@pytest.mark.parametrize("year", [{}, NEXT])
def test_44ad_six_and_eight_percent(year):
    r = new4(**ad(small(10000000, bank=7000000, cash=400000)), **year)  # 6% of 70 lakh + 8% of 30 lakh
    assert r["business"]["income_44AD"] == 420000 + 240000 == r["total_income"]


def test_44ad_declared_profit():
    assert new4(**ad(small(5000000, declared_profit=900000)))["total_income"] == 900000
    low = new4(**ad(small(5000000, declared_profit=100000)))
    assert low["total_income"] == 300000 and warned(low, "less than the presumptive profit")


@pytest.mark.parametrize("turnover, cash, allowed", [(20000000, 20000000, True), (20000010, 1000001, False), (20000010, 1000000, True), (30000000, 1500000, True), (30000001, 0, False)])
def test_44ad_turnover_limits(turnover, cash, allowed):
    assert ("above the limit of s.44AD:" in issues4(**ad(small(turnover, bank=0, cash=cash)))) is not allowed


@pytest.mark.parametrize("receipts, cash, allowed", [(5000000, 5000000, True), (5000001, 250001, False), (7500000, 375000, True), (7500001, 0, False)])
def test_44ada_limits(receipts, cash, allowed):
    r = compute_itr4(t4(**ada(receipts, cash)))
    assert r["eligible"] is allowed
    if allowed:
        assert r["new_regime"]["business"]["income_44ADA"] == (receipts + 1) // 2


def test_44ae_by_weight_and_month():
    """16 t for 12 months at Rs 1,000 a ton; exactly 12,000 kg is not heavy: Rs 7,500 a month."""
    r = new4(presumptive={"goods_carriages": [lorry(16000), lorry(12000, 5, "b"), lorry(12500, 1, "c", declared_profit=20000)]})
    assert r["business"]["income_44AE"] == 192000 + 37500 + 20000


def test_44ae_ten_vehicles():
    eleven = [lorry(5000, 6, str(i)) for i in range(11)]
    assert "give most_carriages_at_a_time" in issues4(presumptive={"goods_carriages": eleven})
    assert issues4(presumptive={"goods_carriages": eleven, "most_carriages_at_a_time": 10}) == ""
    assert "up to ten" in issues4(presumptive={"goods_carriages": eleven, "most_carriages_at_a_time": 11})
    assert "owned all year" in issues4(presumptive={"goods_carriages": [lorry(5000, 12, str(i)) for i in range(11)], "most_carriages_at_a_time": 10})


@pytest.mark.parametrize("facts, message", [
    (dict(ad(small(100000), barred_from_44ad=True)), "five years"), (dict(ad(small(100000), earns_commission_or_brokerage=True)), "commission"),
    (dict(ad(small(100000), runs_an_agency=True)), "agency"), (dict(ad(small(100000)), claims_deduction_for_units=True), "10AA"),
    (dict(ada(100000), status="huf"), "family cannot use s.44ADA"), (dict(ad(small(100000)), resident_ordinarily=False), "Not resident"),
    (dict(ad(small(100000)), status="firm", is_llp=True), "ITR-5"), (dict(ad(small(100000)), ltcg_112a=125001), "above Rs 1.25 lakh"),
    (dict(ad(small(100000)), has_foreign_tax_relief=True), "paid abroad"), (dict(ad(small(100000)), agricultural_income=5001), "Agricultural"),
    (dict(ad(small(100000)), has_other_business=True), "not presumptive"), (dict(ad(small(100000)), is_company_director=True), "director"),
    (dict(ad(small(100000)), has_brought_forward_loss=True), "loss"), (dict(), "No presumptive income"),
    (dict(ad(small(100000)), has_deferred_esop_tax=True), "put off"), (dict(ad(small(100000)), has_income_with_tds_in_another_name=True), "another person's name"),
    ({"presumptive": {"businesses": [small(100000)], "professions": [{"name": "x", "receipts": 1, "received_in_cash": 0}]}}, "s.44AD(6)")])
def test_who_cannot_use_it(facts, message):
    assert message in issues4(**facts)


def test_tds_on_cash_withdrawals_does_not_rule_it_out():
    """Rule 12(1)(ca) and Rule 164(6) of 2026 do not name s.194N. For ITR-1, Rule 12(1)(a)(VII) does."""
    assert issues4(**ad(small(100000)), has_tds_194n_or_deferred_esop_tax=True) == ""


def test_a_lorry_replaced_in_the_same_month():
    """Never more than ten at a time, but 121 months: 9 x 12, then April to June and June to March."""
    lorries = [lorry(5000, 12, str(i)) for i in range(9)] + [lorry(5000, 3, "old"), lorry(5000, 10, "new")]
    r = new4(presumptive={"goods_carriages": lorries, "most_carriages_at_a_time": 10})
    assert r["business"]["income_44AE"] == 121 * 7500 and any("VR 141" in w for w in r["warnings"])


def test_income_above_50_lakh():
    r = new4(**ad(small(20000000, declared_profit=5000010)))
    assert not r["usable"] and "use ITR-3" in " ".join(r["issues"])


def test_with_salary_house_and_the_rebate():
    """Salary 5,75,000 - 75,000; shop 6,00,000; house loss lost in the new regime. Total 11,00,000: no tax."""
    facts = dict(ad(small(10000000)), salaries=[{"gross_salary": 575000}], house_properties=[{"kind": "self_occupied", "loan_interest": 150000}])
    assert (new4(**facts)["total_income"], new4(**facts)["net_tax"]) == (1100000, 0)
    # Old: 5,25,000 + 6,00,000 - 1,50,000 = 9,75,000; tax 12,500 + 95,000 = 1,07,500; with cess 1,11,800
    assert (old4(**facts)["total_income"], old4(**facts)["net_tax"]) == (975000, 111800)


def test_a_house_loss_from_april_2026_is_not_set_against_presumptive_income():
    house = [{"kind": "self_occupied", "loan_interest": 150000}]
    r = old4(**ad(small(10000000)), house_properties=house, **NEXT)  # s.58(4) of the new Act
    assert not r["usable"] and "must be carried forward: use ITR-3" in " ".join(r["issues"])
    both = old4(**ad(small(10000000)), house_properties=house, salaries=[{"gross_salary": 250000}], **NEXT)
    assert both["total_income"] == 600000 + 200000 - 150000


def test_huf():
    """No rebate u/s 87A: 6,00,000 less 4,00,000 at 5%."""
    r = new4(**ad(small(10000000)), status="huf")
    assert (r["net_tax"], r["rebate_87A"]) == (10400, 0)


def test_firm():
    """30% and cess on the whole income, from the first rupee; no choice of regime. Donation of 1,00,000 at 50% within 10%: limit 60,000, so 30,000."""
    facts = dict(ad(small(10000000)), status="firm", deductions={"donations_80g_50_with_limit": 100000, "section_80c": 150000})
    r = compute_itr4(t4(**facts))
    assert r["lower_tax_regime"] == "old" and not r["new_regime"]["usable"]
    old = r["old_regime"]
    assert (old["total_income"], old["net_tax"]) == (570000, 177840)
    assert warned(old, "only donations") and r["old_regime"]["usable"]


def test_a_firm_filing_late_still_has_its_rate_and_pays_the_fee():
    r = compute_itr4(t4(**ad(small(1000000)), status="firm", filing_date="2026-09-01"))["old_regime"]  # income 60,000, below any limit
    assert r["usable"] and r["fee_234F"] == 1000


def test_partners_pay_only_from_44ae():
    """10 lorries of 20 t: 24,00,000. Interest 1,80,000 at 18% allowed at 12%: 1,20,000. Book profit 22,80,000: 90% of 6 lakh + 60% of 16.8 lakh = 15,48,000."""
    facts = dict(status="firm", presumptive={"goods_carriages": [lorry(20000, 12, str(i)) for i in range(10)],
                                             "partners_pay": {"interest": 180000, "interest_rate_percent": 18, "pay_of_working_partners": 2000000}})
    r = old4(**facts)
    assert r["business"]["income_44AE"] == 2400000 - 120000 - 1548000 and warned(r, "40(b)")
    shop = old4(status="firm", presumptive={"businesses": [small(10000000)], "partners_pay": {"interest": 100000}})
    assert shop["total_income"] == 600000


def test_due_date_is_31_august():
    in_time = new4(**ad(small(20000000)), filing_date="2026-08-31", tds_tcs=30000)
    late = new4(**ad(small(20000000)), filing_date="2026-09-01", tds_tcs=30000)
    assert (in_time["fee_234F"], late["fee_234F"]) == (0, 5000) and in_time["due_date"] == "2026-08-31"


def test_234a_starts_from_september():
    """13,00,000 of 44ADA income: 75,000 + cess = 78,000. Filed 10 Oct: September and October."""
    r = new4(**ada(2600000), filing_date="2026-10-10")
    assert (r["net_tax"], r["interest_234A"]) == (78000, 1560)


def test_one_instalment_of_advance_tax():
    """78,000 due by 15 March: 1% for one month; nothing if paid that day. A lorry owner pays in four instalments."""
    assert new4(**ada(2600000))["interest_234C"] == 780
    assert new4(**ada(2600000), advance_tax=[{"paid_on": "2026-03-15", "amount": 78000}])["interest_234C"] == 0
    r = new4(presumptive={"goods_carriages": [lorry(16000, declared_profit=1300000)]}, advance_tax=[{"paid_on": "2026-03-15", "amount": 78000}])
    # 15% of 78,000 = 11,700; 45% = 35,100; 75% = 58,500: 3% of each
    assert r["interest_234C"] == 351 + 1053 + 1755


def test_a_senior_with_business_pays_advance_tax():
    assert new4(**ada(2600000), date_of_birth="1950-01-01")["interest_234C"] == 780


def test_old_regime_needs_the_form():
    facts = ad(small(20000000))
    assert warned(old4(**facts), "Form 10-IEA by 31 Aug 2026")
    late = dict(facts, filing_date="2026-09-10")
    assert not old4(**late)["usable"]
    assert old4(**late, regime_option={"filed_on": "2026-08-31"})["usable"]
    assert not old4(**late, regime_option={"filed_on": "2026-09-01"})["usable"]


def test_the_option_goes_on_until_withdrawn_once():
    facts = dict(ad(small(20000000)), filing_date="2026-09-10")
    went_on = compute_itr4(t4(**facts, regime_option={"old_regime_chosen_earlier": True}))
    assert went_on["old_regime"]["usable"] and not went_on["new_regime"]["usable"]
    for gone in ({"withdrawn_on": "2026-08-01"}, {"withdrawn_earlier": True}):
        r = compute_itr4(t4(**facts, regime_option={"old_regime_chosen_earlier": True, **gone}))
        assert r["new_regime"]["usable"] and not r["old_regime"]["usable"]


def test_from_april_2026_the_option_is_in_the_return():
    facts = ad(small(20000000))
    assert old4(**facts, **NEXT)["usable"] and not warned(old4(**facts, **NEXT), "10-IEA")
    assert not old4(**facts, income_year="2026-27", filing_date="2027-09-10", regime_option={"filed_on": "2027-08-01"})["usable"]


def test_updated_return_without_an_earlier_one_keeps_the_old_regime():
    facts = dict(ad(small(20000000)), filing_date="2027-05-01")
    details = UpdatedReturn(filing_date="2027-05-01")
    went_on = compute_updated_return(t4(**facts, regime_option={"old_regime_chosen_earlier": True}), details)
    assert went_on["computation"]["regime"] == "old"
    assert compute_updated_return(t4(**facts), details)["computation"]["regime"] == "new"


def test_must_file_by_turnover():
    """Income below every limit, but turnover above Rs 60 lakh or receipts above Rs 10 lakh (Rule 12AB)."""
    late = {"filing_date": "2026-09-10"}
    assert new4(**ad(small(6000001, bank=6000001)), **late)["fee_234F"] == 1000 and new4(**ad(small(6000000)), **late)["fee_234F"] == 0
    assert must_file_for_receipts(0, 1000001) and not must_file_for_receipts(6000000, 1000000)


def test_business_that_began_in_the_year():
    """Lorries from 1 December: nothing is due in June or September."""
    facts = dict(presumptive={"goods_carriages": [lorry(16000, declared_profit=1300000)]}, advance_tax=[{"paid_on": "2025-12-15", "amount": 58500}, {"paid_on": "2026-03-15", "amount": 19500}])
    assert new4(**facts)["interest_234C"] == 351 + 1053
    assert new4(**facts, first_business_started_on="2025-12-01")["interest_234C"] == 0


def test_revised_return_after_the_due_date():
    """An old-regime choice made in Form 10-IEA by 31 August is open to a revised return, even if the first return used the new regime."""
    facts = dict(ad(small(20000000)), filing_date="2026-08-20")
    details = RevisedReturn(filing_date="2026-10-01", original_regime="new")
    assert not compute_revised_return(t4(**facts), details)["old_regime"]["usable"]
    assert compute_revised_return(t4(**facts, regime_option={"filed_on": "2026-08-15"}), details)["old_regime"]["usable"]


def test_a_royalty_deduction_closes_44ad_but_not_44ada():
    """80QQB is in Part C of Chapter VI-A. s.44AD, Explanation (a)(ii), bars it; s.44ADA has no such condition."""
    facts = dict(date_of_birth="1980-01-01", filing_date="2026-07-20", other_sources=dict(other=200000), deductions=dict(section_80qqb=200000))
    issues = lambda p: " ".join(compute_itr3(Itr3Taxpayer(**facts, **p))["issues"])
    assert "80-IA to 80RRB" in issues(ad(small(100000))) and "80-IA" not in issues(ada(100000))


def test_itr1_is_closed_by_tds_in_another_name():
    assert "another person's name" in compute_itr1(tp(1000000, has_income_with_tds_in_another_name=True))["issues"][0]


def test_no_deduction_for_interest_that_a_house_loss_used_up():
    """From April 2026 no loss goes against presumed profit. The house loss of 2,00,000 uses up the interest of 50,000, so 9,00,000 is left with no 80TTB."""
    house = {"kind": "let_out", "annual_rent": 100000, "loan_interest": 270000}
    r = old4(**ad(small(15000000)), **NEXT | {"date_of_birth": "1950-06-15"}, other_sources={"deposit_interest": 50000}, house_properties=[house])
    assert r["deductions_chapter_via"]["total_allowed"] == 0 and r["total_income"] == 900000
