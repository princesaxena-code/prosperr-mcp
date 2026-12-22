"""Revised returns u/s 139(5) and updated returns (ITR-U) u/s 139(8A) / 140B.

Expected figures are worked out by hand, except the published illustration, which comes from
an ICAI Nagpur branch presentation on updated returns.

The shared case: total income 20 lakh, net tax 2,08,000, TDS 1,08,000. The original return paid
1,09,050 on 20 Jul 2026 (tax 1,00,000 + 234B 4,000 + 234C 5,050). Income of 1,00,000 was missed:
corrected tax is (2,00,000 + 25% of 1,00,000) x 1.04 = 2,34,000, which is 26,000 more.
"""
import pytest

from prosperr.engine import compare_with_winman, compute_itr1, compute_revised_return, compute_updated_return
from prosperr.models import RevisedReturn, UpdatedReturn
from tests.helpers import tp

PAID = [{"paid_on": "2026-07-20", "amount": 109050}]
EARLIER = {"filing_date": "2026-07-20", "regime": "new", "net_tax": 208000, "interest_234b_234c_paid": 9050}


def revised(t, on, regime="new", **kw):
    return compute_revised_return(t, RevisedReturn(filing_date=on, original_regime=regime, **kw))


def updated(t, on, earlier=None, **kw):
    return compute_updated_return(t, UpdatedReturn(filing_date=on, earlier_return=earlier, **kw))


def corrected(**kw):
    return tp(2175000, tds_tcs=108000, self_assessment_tax=PAID, **kw)


def lines(r, *names):
    return tuple(r[n] for n in names)


CHARGES = ("interest_234A", "interest_234B", "interest_234C", "fee_234F", "fee_234I")


# --- Revised return --------------------------------------------------------------

def test_original_return_of_the_shared_case_is_fully_paid():
    r = compute_itr1(tp(2075000, tds_tcs=108000, self_assessment_tax=PAID))["new_regime"]
    assert r["tax_payable"] == r["refund"] == 0


def test_revised_by_31_december():
    # 234C on 1,26,000: 567 + 1,701 + 2,835 + 1,260 = 6,363. 234B Apr-Jul: 1,260 x 4 = 5,040.
    # Those clear 11,403 of the challan; 97,647 goes to tax, leaving 28,353: 283 x 5 (Aug-Dec) = 1,415.
    r = revised(corrected(), "2026-12-20")["new_regime"]
    assert lines(r, *CHARGES) == (0, 6455, 6363, 0, 0)
    assert (r["net_tax"], r["tax_payable"]) == (234000, 29770)


def test_revised_in_the_next_calendar_year_adds_fee_and_interest():
    r = revised(corrected(), "2027-02-10")["new_regime"]
    assert lines(r, *CHARGES) == (0, 5040 + 283 * 7, 6363, 0, 5000)
    assert r["tax_payable"] == 35330


@pytest.mark.parametrize("on,gross,fee", [("2026-12-31", 500000, 0), ("2027-01-01", 575000, 1000), ("2027-01-01", 575010, 5000)])
def test_234i_fee_boundaries(on, gross, fee):
    assert revised(tp(gross), on)["new_regime"]["fee_234I"] == fee


def test_revising_a_belated_return_keeps_the_original_date_for_234a_and_234f():
    result = revised(tp(2075000, tds_tcs=108000, filing_date="2026-09-10"), "2027-01-10")
    # 234A Aug-Sep only; 234B Apr 2026-Jan 2027.
    assert lines(result["new_regime"], *CHARGES) == (2000, 10000, 5050, 5000, 5000)
    assert not result["old_regime"]["usable"]


@pytest.mark.parametrize("original,on,old_allowed", [
    ("new", "2026-07-31", True), ("new", "2026-08-01", False), ("old", "2026-12-20", True)])
def test_old_regime_cannot_be_opted_for_after_the_due_date(original, on, old_allowed):
    r = revised(tp(1000000), on, original)
    assert r["old_regime"]["usable"] == old_allowed and r["new_regime"]["usable"]
    assert any("31 Jul 2026" in m for m in r["old_regime"]["issues"]) != old_allowed
    if not old_allowed:
        assert r["lower_tax_regime"] == "new"


def test_regime_change_that_is_possible_gives_a_warning():
    r = revised(tp(1000000), "2026-12-20", "old")
    assert any("changes the regime" in w for w in r["new_regime"]["warnings"]) and not r["old_regime"]["warnings"]


@pytest.mark.parametrize("received,pay_back,further", [(60000, 7500, 0), (40000, 0, 12500), (52500, 0, 0)])
def test_refund_already_received(received, pay_back, further):
    r = revised(tp(1500000, tds_tcs=150000), "2026-12-20", refund_received=received)["new_regime"]
    assert (r["refund"], r["refund_to_pay_back"], r["further_refund"]) == (52500, pay_back, further)


@pytest.mark.parametrize("on,kw", [("2027-04-01", {}), ("2026-07-19", {}), ("2026-12-20", {"assessment_completed": True})])
def test_revision_refused(on, kw):
    r = revised(tp(1000000), on, **kw)
    assert not r["eligible"] and r["issues"] and "new_regime" not in r


def test_revising_unchanged_figures_changes_nothing():
    t = tp(1500000, tds_tcs=100000)
    a, b = compute_itr1(t)["new_regime"], revised(t, "2026-07-25")["new_regime"]
    assert b.pop("fee_234I") == 0 and a == b


# --- Updated return ----------------------------------------------------------------

def test_published_illustration():
    """Income 40 lakh raised to 41 lakh, old regime, prepaid tax 20 lakh, refund of 10,03,820 received
    (9,47,000 + interest 56,820), 50% rate: net tax 88,020, additional tax 44,010, total 1,32,030."""
    t = tp(0, other_sources={"other": 4100000}, tds_tcs=2000000)
    r = updated(t, "2028-06-01", {"filing_date": "2026-07-20", "regime": "old", "net_tax": 1053000,
                                  "refund_claimed": 947000, "refund_received": 1003820})["computation"]
    assert r["net_tax"] == 1084200
    assert lines(r, "tax_and_interest_due", "additional_tax", "total_payable") == (88020, 44010, 132030)


def test_updated_with_no_earlier_return():
    # Tax due 1,00,000. 234A Aug 2026-May 2027: 10 months. 234B Apr 2026-May 2027: 14 months.
    r = updated(tp(2075000, tds_tcs=108000, filing_date="2027-05-10"), "2027-05-10")["computation"]
    assert lines(r, *CHARGES[:4]) == (10000, 14000, 5050, 5000)
    assert r["tax_and_interest_due"] == 129050
    # 25% of 1,29,050, not of the fee.
    assert (r["additional_tax"], r["total_payable"]) == (32263, 166310)
    assert r["regime"] == "new"


def test_updated_after_an_earlier_return():
    # 234B on the unpaid 26,000: 260 x 14 = 3,640. 234C 6,363. Less 9,050 already paid = 953.
    r = updated(corrected(), "2027-05-10", EARLIER)["computation"]
    assert lines(r, *CHARGES[:4]) == (0, 3640, 6363, 0)
    assert lines(r, "tax_due", "interest_due") == (26000, 953)
    assert (r["additional_tax"], r["total_payable"]) == (6738, 33690)


def test_fee_paid_with_a_belated_return_is_not_treated_as_tax():
    paid = [{"paid_on": "2026-09-10", "amount": 121050}]  # tax 1,00,000 + 234A 2,000 + 234B 6,000 + 234C 5,050 + fee 5,000, plus 3,000 extra tax
    t = tp(2175000, tds_tcs=108000, filing_date="2026-09-10", self_assessment_tax=paid)
    e = {**EARLIER, "filing_date": "2026-09-10", "interest_234a_paid": 2000, "interest_234b_234c_paid": 11050, "fees_paid": 5000}
    r = updated(t, "2027-05-10", e)["computation"]
    assert r["tax_due"] == 234000 - 108000 - (121050 - 2000 - 11050 - 5000) and r["fee_234F"] == 0


def test_unpaid_and_demand_tax_are_left_out_of_the_base():
    base = updated(corrected(), "2027-05-10", EARLIER)["computation"]
    r = updated(corrected(), "2027-05-10", {**EARLIER, "amount_left_unpaid": 4000})["computation"]
    assert base["tax_due"] - r["tax_due"] == 4000 and any("paid separately" in w for w in r["warnings"])
    assert updated(corrected(), "2027-05-10", {**EARLIER, "regular_assessment_tax_paid": 4000})["computation"]["tax_due"] == 22000


@pytest.mark.parametrize("on,percent", [
    ("2027-04-01", 25), ("2028-03-31", 25), ("2028-04-01", 50), ("2029-03-31", 50),
    ("2029-04-01", 60), ("2030-03-31", 60), ("2030-04-01", 70), ("2031-03-31", 70)])
def test_additional_tax_rates(on, percent):
    assert updated(corrected(), on, EARLIER)["computation"]["additional_tax_percent"] == percent
    notice = updated(corrected(), on, EARLIER, notice_148_reply_by=on)["computation"]
    assert notice["additional_tax_percent"] == percent + 10


@pytest.mark.parametrize("on,kw", [
    ("2031-04-01", {}), ("2027-03-31", {}), ("2027-05-10", {"notice_148_reply_by": "2027-05-09"}),
    *[("2027-05-10", {flag: True}) for flag in (
        "updated_return_already_filed", "search_survey_or_seizure", "assessment_pending_or_completed",
        "information_received_or_prosecution", "notice_148a_after_36_months")]])
def test_updated_return_refused(on, kw):
    r = updated(corrected(), on, EARLIER, **kw)
    assert not r["eligible"] and r["issues"] and "computation" not in r


def test_no_earlier_return_opens_on_1_january():
    def on(d): return updated(tp(2075000, filing_date=d), d)
    assert on("2027-01-01")["eligible"] and not on("2026-12-31")["eligible"]
    assert not updated(tp(2075000), "2027-05-10")["eligible"]  # the two dates disagree


def test_updated_return_cannot_reduce_tax_or_claim_a_refund():
    lower = updated(tp(1975000, tds_tcs=0), "2027-05-10", {**EARLIER, "interest_234b_234c_paid": 0})
    assert any("cannot reduce" in m for m in lower["issues"])
    refund = updated(tp(1500000, tds_tcs=150000, filing_date="2027-05-10"), "2027-05-10")
    assert not refund["eligible"] and "total_payable" not in refund["computation"]


def test_updated_return_keeps_the_earlier_regime():
    e = {"filing_date": "2026-07-20", "regime": "old", "net_tax": 0}
    assert updated(tp(1500000), "2027-05-10", e)["computation"]["regime"] == "old"
    late = updated(tp(1500000, filing_date="2026-09-10"), "2027-05-10", {**e, "filing_date": "2026-09-10"})
    assert any("belated" in m for m in late["issues"])  # old regime was never available


def test_later_filing_never_costs_less():
    totals = [updated(corrected(), f"{y}-{m:02d}-15", EARLIER)["computation"]["total_payable"]
              for y in range(2027, 2031) for m in range(1, 13) if (y, m) >= (2027, 4)]
    assert totals == sorted(totals)


# --- Winman comparison ---------------------------------------------------------------

def test_compare_revised_and_updated():
    rev = RevisedReturn(filing_date="2027-02-10", original_regime="new")
    assert compare_with_winman(corrected(), "new", {"fee_234I": 5000, "tax_payable": 35330}, revised=rev)["match"]
    upd = UpdatedReturn(filing_date="2027-05-10", earlier_return=EARLIER)
    assert compare_with_winman(corrected(), "new", {"additional_tax": 6738, "total_payable": 33690}, updated=upd)["match"]
    r = compare_with_winman(corrected(), "new", {"total_payable": 33700}, updated=upd)
    assert r["differences"] == [{"line": "total_payable", "prosperr": 33690, "winman": 33700, "difference": -10}]
    with pytest.raises(ValueError): compare_with_winman(corrected(), "old", {"net_tax": 1}, updated=upd)
    with pytest.raises(ValueError): compare_with_winman(corrected(), "new", {"net_tax": 1}, revised=rev, updated=upd)
    with pytest.raises(ValueError): compare_with_winman(corrected(), "new", {"fee_234I": 0})
