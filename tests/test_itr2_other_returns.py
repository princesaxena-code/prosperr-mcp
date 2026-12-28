"""Revised, notice, condoned and updated returns on ITR-2: scenario 42. Figures are worked out by hand from the Act."""
from prosperr.engine import compute_itr2, compute_revised_return, compute_special_return, compute_updated_return
from prosperr.models import RevisedReturn, SpecialReturn, UpdatedReturn
from tests.helpers import tp2


def gain(amount, term="short", kind="listed_equity"):
    return dict(kind=kind, term=term, sale_price=max(0, amount), cost=max(0, -amount))


def updated(t, filed_on="2027-05-10", **earlier):
    base = dict(filing_date="2026-07-20", regime="new", net_tax=208000)
    return compute_updated_return(t, UpdatedReturn(filing_date=filed_on, earlier_return={**base, **earlier}))


def test_revised_return_adds_a_forgotten_gain():
    t = tp2(2075000, tds_tcs=208000, sales=[gain(100000)])
    r = compute_revised_return(t, RevisedReturn(filing_date="2027-01-10", original_regime="new"))["new_regime"]
    assert (r["net_tax"], r["fee_234I"], r["interest_234A"]) == (228800, 5000, 0)
    assert r["interest_234B"] == 208 * 10  # April 2026 to January 2027 on 20,800


def test_revised_return_keeps_the_loss_of_a_return_filed_on_time():
    t = tp2(2075000, tds_tcs=208000, sales=[gain(-100000)])
    r = compute_revised_return(t, RevisedReturn(filing_date="2026-12-10", original_regime="new"))["new_regime"]
    assert r["losses_carried_forward"]["short_term"] == 100000


def test_reply_to_a_notice():
    t = tp2(2075000, tds_tcs=208000, sales=[gain(100000)], filing_date="2027-05-10")
    r = compute_special_return(t, SpecialReturn(filed_under="142(1)", filing_date="2027-05-10", notice_or_order_date="2027-04-20",
                                                reply_by="2027-05-15"))
    assert r["new_regime"]["net_tax"] == 228800 and r["new_regime"]["fee_234F"] == 5000 and not r["old_regime"]["usable"]


def test_order_can_allow_the_loss_of_a_late_return():
    facts = dict(tds_tcs=208000, sales=[gain(-100000)], filing_date="2027-05-10")
    order = SpecialReturn(filed_under="119(2)(b)", filing_date="2027-05-10", notice_or_order_date="2027-04-20")
    lost = compute_special_return(tp2(2075000, **facts), order)["new_regime"]
    kept = compute_special_return(tp2(2075000, late_loss_allowed=True, **facts), order)["new_regime"]
    assert (lost["losses_carried_forward"]["short_term"], kept["losses_carried_forward"]["short_term"]) == (0, 100000)


def test_updated_return_adds_a_gain():
    r = updated(tp2(2075000, tds_tcs=208000, sales=[gain(100000)]))
    c = r["computation"]
    assert r["eligible"] and (c["net_tax"], c["tax_due"]) == (228800, 20800)
    assert c["interest_due"] == 208 * 14 + (31 + 93 + 156) * 3 + 208  # 234B to May 2027, and 234C on 20,800
    assert c["additional_tax"] == (20800 + c["interest_due"] + 2) // 4


def test_updated_return_can_only_reduce_a_loss():
    t = tp2(2075000, tds_tcs=208000, sales=[gain(-60000)])
    r = updated(t, losses_carried_forward=100000)
    assert r["eligible"] and r["computation"]["total_payable"] == 0
    assert any("each later year" in w for w in r["computation"]["warnings"])
    same = updated(t, losses_carried_forward=60000)  # nothing changes: s.139(8A) does not forbid it
    assert same["eligible"] and any("may not accept" in w for w in same["computation"]["warnings"])
    loss_only = tp2(0, salaries=[], sales=[gain(-60000)])
    assert any("return of a loss" in i for i in updated(loss_only, net_tax=0, losses_carried_forward=50000)["issues"])


def test_itr2_issues_apply_to_every_return():
    t = tp2(1000000, has_business_income=True)
    assert "ITR-3" in compute_revised_return(t, RevisedReturn(filing_date="2026-12-10", original_regime="new"))["issues"][0]


def test_revised_return_without_changes_equals_the_original():
    t = tp2(3075000, sales=[gain(300000), gain(900000, "long", "unlisted_shares")], other_sources=dict(dividend=50000))
    a = compute_itr2(t)["new_regime"]
    b = compute_revised_return(t, RevisedReturn(filing_date="2026-07-25", original_regime="new"))["new_regime"]
    assert all(b[k] == v for k, v in a.items())
