"""Returns filed in reply to a notice (s.142(1), 148, 139(9)) or late with permission (s.119(2)(b)).

Expected figures are worked out by hand. The shared case is the one in test_revised_updated.py: total income
20 lakh, net tax 2,08,000, TDS 1,08,000, so 1,00,000 is due. With the missed income of 1,00,000 added, tax is 2,34,000.
"""
import pytest
from pydantic import ValidationError

from prosperr.engine import compute_special_return
from prosperr.models import SpecialReturn
from tests.helpers import tp

PAID = [{"paid_on": "2026-07-20", "amount": 109050}]
CHARGES = ("interest_234A", "interest_234B", "interest_234C", "fee_234F")


def special(t, under, on, notice, reply_by=None, **kw):
    return compute_special_return(t, SpecialReturn(filed_under=under, filing_date=on, notice_or_order_date=notice,
                                                   reply_by=reply_by, **kw))


def charges(r):
    return tuple(r[n] for n in CHARGES)


def shared(on, **kw):
    return tp(2075000, tds_tcs=108000, filing_date=on, **kw)


def corrected():
    return tp(2175000, tds_tcs=108000, self_assessment_tax=PAID)


# --- No earlier return -----------------------------------------------------------

@pytest.mark.parametrize("under,extra", [("142(1)", {"reply_by": "2027-06-15"}), ("148", {"reply_by": "2027-06-15"}), ("119(2)(b)", {})])
def test_first_return_after_the_last_date(under, extra):
    # 1,000 a month: 234A Aug 2026-Jun 2027 is 11 months, 234B Apr 2026-Jun 2027 is 15.
    # 234C: 150 x 3 + 450 x 3 + 750 x 3 + 1,000 = 5,050.
    r = special(shared("2027-06-10"), under, "2027-06-10", "2027-05-01", **extra)
    assert (r["return_type"], r["lower_tax_regime"]) == (under, "new")
    n = r["new_regime"]
    assert charges(n) == (11000, 15000, 5050, 5000)
    assert (n["total_liability"], n["tax_payable"]) == (244050, 136050)
    assert not r["old_regime"]["usable"]  # it had to be opted for by 31 Jul 2026


def test_notice_reply_before_the_belated_date_closes():
    n = special(shared("2026-11-10"), "142(1)", "2026-11-10", "2026-10-01", "2026-11-15")["new_regime"]
    assert charges(n) == (4000, 8000, 5050, 5000)


def test_refund_claimed_with_permission():
    # Tax is nil after the 87A rebate, so the whole TDS comes back less the late fee.
    n = special(tp(1000000, tds_tcs=40000, filing_date="2027-08-10"), "119(2)(b)", "2027-08-10", "2027-07-20")["new_regime"]
    assert (charges(n), n["refund"]) == ((0, 0, 0, 5000), 35000)
    assert any("No interest is paid" in w for w in n["warnings"]) and any("234F" in w for w in n["warnings"])


def test_no_late_fee_with_permission_below_the_exemption_limit():
    n = special(tp(300000, tds_tcs=10000, filing_date="2027-08-10"), "119(2)(b)", "2027-08-10", "2027-07-20")["new_regime"]
    assert (n["fee_234F"], n["refund"]) == (0, 10000)


def test_permission_without_a_refund_is_questioned():
    n = special(shared("2027-06-10"), "119(2)(b)", "2027-06-10", "2027-05-01")["new_regime"]
    assert any("compute_updated_return" in w for w in n["warnings"])


# --- After an earlier return -----------------------------------------------------

def test_reply_to_148_after_a_return_filed_on_time():
    # As in the revised-return tests: 234B 5,040 to July 2026, then 283 a month on 28,353,
    # here for the 23 months Aug 2026-Jun 2028. No 234A, 234F or 234-I.
    r = special(corrected(), "148", "2028-06-05", "2028-05-10", "2028-08-31", earlier_regime="new")
    n = r["new_regime"]
    assert charges(n) == (0, 5040 + 283 * 23, 6363, 0)
    assert "fee_234I" not in n
    assert n["tax_payable"] == 34860
    assert not r["old_regime"]["usable"]


def test_reply_to_148_after_a_return_that_was_late():
    # The original was filed in October: its late fee and three months of 234A stay.
    t = tp(2175000, tds_tcs=108000, filing_date="2026-10-05")
    n = special(t, "148", "2028-06-05", "2028-05-10", "2028-08-31", earlier_regime="new")["new_regime"]
    assert (n["interest_234A"], n["fee_234F"]) == (1260 * 3, 5000)


def test_148_does_not_charge_the_revised_return_fee_against_later_payments():
    # 283 x 7 (Aug 2026-Feb 2027) = 1,981 comes out of the 30,000 first; 28,019 goes to tax, leaving 334: 3 x 16 months.
    t = tp(2175000, tds_tcs=108000, self_assessment_tax=[*PAID, {"paid_on": "2027-02-10", "amount": 30000}])
    n = special(t, "148", "2028-06-05", "2028-05-10", "2028-08-31", earlier_regime="new")["new_regime"]
    assert n["interest_234B"] == 5040 + 1981 + 48


def test_148_keeps_an_old_regime_opted_for_in_time():
    r = special(corrected(), "148", "2028-06-05", "2028-05-10", "2028-08-31", earlier_regime="old")
    assert r["old_regime"]["usable"]
    assert any("changes the regime" in w for w in r["new_regime"]["warnings"])


@pytest.mark.parametrize("regime,other", [("new", "old"), ("old", "new")])
def test_defective_return_corrected(regime, other):
    r = special(corrected(), "139(9)", "2026-09-25", "2026-09-15", "2026-09-30", earlier_regime=regime)
    assert r["lower_tax_regime"] == regime and not r[f"{other}_regime"]["usable"]
    if regime == "new":
        assert charges(r["new_regime"]) == (0, 5040 + 283 * 2, 6363, 0)


def test_refund_already_received_is_adjusted():
    t = tp(1500000, tds_tcs=120000)  # net tax 97,500, so the full refund is 22,500
    n = special(t, "139(9)", "2026-09-25", "2026-09-15", "2026-09-30", earlier_regime="new", refund_received=30000)["new_regime"]
    assert (n["refund"], n["refund_to_pay_back"], n["further_refund"]) == (22500, 7500, 0)


# --- When it is refused ----------------------------------------------------------

@pytest.mark.parametrize("under,earlier,message", [
    ("142(1)", None, "best judgment"), ("148", "new", "does not count"), ("139(9)", "new", "never filed"), ("119(2)(b)", None, "order")])
def test_time_allowed_has_passed(under, earlier, message):
    t = shared("2026-07-20" if earlier else "2027-06-10")
    r = special(t, under, "2027-06-10", "2027-05-01", "2027-06-09", earlier_regime=earlier)
    assert not r["eligible"] and any("time allowed" in i and message in i for i in r["issues"])


@pytest.mark.parametrize("t,args,kw,message", [
    (shared("2026-12-20"), ("119(2)(b)", "2026-12-20", "2026-12-01"), {}, "No permission is needed"),
    (shared("2027-06-10"), ("142(1)", "2027-06-10", "2026-07-31", "2027-06-15"), {}, "only after 31 Jul"),
    (shared("2027-06-10"), ("142(1)", "2027-06-10", "2027-06-11", "2027-06-15"), {}, "before the notice"),
    (shared("2026-07-20"), ("142(1)", "2027-06-10", "2027-05-01", "2027-06-15"), {}, "both filing dates"),
    (shared("2026-12-20"), ("148", "2027-06-10", "2026-12-01", "2027-06-15"), {"earlier_regime": "new"}, "before the earlier return"),
    (shared("2027-02-01"), ("148", "2027-06-10", "2027-05-01", "2027-06-15"), {"earlier_regime": "new"}, "First return after|first return after"),
])
def test_refused(t, args, kw, message):
    r = special(t, *args, **kw)
    assert not r["eligible"]
    assert any(m in i for i in r["issues"] for m in message.split("|")), r["issues"]


@pytest.mark.parametrize("fields", [
    {"filed_under": "142(1)"}, {"filed_under": "148"}, {"filed_under": "139(9)", "reply_by": "2027-06-15"},
    {"filed_under": "142(1)", "reply_by": "2027-06-15", "earlier_regime": "new"}, {"filed_under": "119(2)(b)", "earlier_regime": "old"},
    {"filed_under": "148", "reply_by": "2027-06-15", "refund_received": 100}])
def test_missing_or_conflicting_facts_are_asked_for(fields):
    with pytest.raises(ValidationError):
        SpecialReturn(filing_date="2027-06-10", notice_or_order_date="2027-05-01", **fields)
