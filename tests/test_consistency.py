"""Relations that must hold between results, whatever the figures: on random taxpayers of both forms. No utility is needed."""
import json
import os
import random
from datetime import date, timedelta

import pytest

from prosperr.engine import compute_itr1, compute_itr2, compute_revised_return, compute_special_return, compute_updated_return
from prosperr.itr2.models import Itr2Taxpayer
from prosperr.models import CommonFacts, EarlierReturn, RevisedReturn, SpecialReturn, UpdatedReturn
from tests.invented import itr1_taxpayer
from tests.invented_gains import with_everything, with_gains, with_minimum_tax

CHARGES = ("interest_234A", "interest_234B", "interest_234C", "fee_234F")
MAKERS = {"itr1": itr1_taxpayer, "gains": with_gains, "minimum_tax": with_minimum_tax, "everything": with_everything}
ROUNDS = int(os.environ.get("ROUNDS", 60))  # people of each kind


def compute(t):
    return (compute_itr2 if isinstance(t, Itr2Taxpayer) else compute_itr1)(t)


def regimes(result):
    return [r for r in (result.get("new_regime"), result.get("old_regime")) if r and "net_tax" in r]


def pairs(before, after):
    """The same regime in two results, where both could be worked out."""
    a, b = ({r["regime"]: r for r in regimes(x)} for x in (before, after))
    return [(a[k], b[k]) for k in a if k in b]


def changed(t, **more):
    """A copy with some inputs replaced, checked again as new input is."""
    return type(t)(**(t.model_dump() | more))


def with_sources(t, **more):
    return changed(t, other_sources=t.other_sources.model_dump() | more)


def without_choices(t):
    """Without what can lower the tax as income goes up: the utility's formula for tax put off on start-up shares, and a claim kept
    although it brings in minimum tax."""
    if not isinstance(t, Itr2Taxpayer):
        return t
    return changed(t, startup_shares={}, deductions=t.deductions.model_dump() | dict(claim_royalties_despite_minimum_tax=False))


def paid_challans(t, rng):
    """Adds advance and self-assessment tax, and sometimes a late filing date."""
    filed = date(2026, 5, 1) + timedelta(days=rng.randrange(240))
    return changed(t, filing_date=filed, tds_tcs=rng.choice([0, rng.randrange(900000)]),
                   advance_tax=[dict(paid_on=date(2025, 4, 1) + timedelta(days=rng.randrange(365)), amount=rng.randrange(1, 400000)) for _ in range(rng.randrange(4))],
                   self_assessment_tax=[dict(paid_on=date(2026, 4, 1) + timedelta(days=rng.randrange((filed - date(2026, 4, 1)).days + 1)),
                                             amount=rng.randrange(1, 200000)) for _ in range(rng.randrange(3))])


@pytest.fixture(params=MAKERS)
def people(request):
    rng = random.Random(f"consistency {request.param}")
    return rng, [MAKERS[request.param](rng) for _ in range(ROUNDS)]


def as_itr2(t):
    """An ITR-1 taxpayer on ITR-2."""
    facts = {k: v for k, v in t.model_dump().items() if k in CommonFacts.model_fields}
    gain = [dict(kind="listed_equity", term="long", sale_price=t.ltcg_112a, cost=0)] if t.ltcg_112a else []
    return Itr2Taxpayer(**facts, sales=gain)


def test_itr1_and_itr2_agree_on_the_same_person():
    rng, compared = random.Random(41), 0
    for _ in range(400):
        t = paid_challans(itr1_taxpayer(rng), rng)
        for one, two in pairs(compute_itr1(t), compute_itr2(as_itr2(t))):
            if any("ITR-2" in issue for issue in one["issues"]):
                continue
            compared += 1
            # ITR-1 rounds the part at slab rates on its own, so tax can differ by the tax on Rs 10: all of it just above Rs 12 lakh
            assert abs(one["net_tax"] - two["net_tax"]) <= 11, t.model_dump_json(exclude_defaults=True)
            if one["net_tax"] == two["net_tax"]:
                assert [one[k] for k in CHARGES] == [two[k] for k in CHARGES]
                assert abs(one["tax_payable"] - one["refund"] - two["tax_payable"] + two["refund"]) <= 10  # paise can decide the last Rs 10
    assert compared > 700


def test_the_lines_add_up(people):
    rng, all_of_them = people
    for t in all_of_them:
        t = paid_challans(t, rng)
        result = compute(t)
        json.dumps(result)
        for r in regimes(result):
            assert r["net_tax"] >= 0 and all(r[k] >= 0 for k in CHARGES)
            assert abs(r["gross_total_income"] - r["deductions_chapter_via"]["total_allowed"] - r["total_income"]) <= 5
            assert r["total_liability"] == r["net_tax"] + sum(r[k] for k in CHARGES)
            paid = r["tds_tcs"] + r["advance_tax"] + r["self_assessment_tax"]
            assert abs(r["total_liability"] - paid - r["tax_payable"] + r["refund"]) <= 5
            assert not (r["tax_payable"] and r["refund"])
        usable = [r for r in regimes(result) if r["usable"]]
        if usable:
            best = min(usable, key=lambda r: r["total_liability"])
            assert next(r for r in usable if r["regime"] == result["lower_tax_regime"])["total_liability"] == best["total_liability"]


def test_more_income_never_means_less_tax(people):
    rng, all_of_them = people
    for t in all_of_them:
        t, more = without_choices(t), rng.choice([1000, 25000, 700000])
        kind = "machinery_rent" if isinstance(t, Itr2Taxpayer) else "other"  # no deduction goes up with it, unlike interest and royalty
        for before, after in pairs(compute(t), compute(with_sources(t, **{kind: getattr(t.other_sources, kind) + more}))):
            if before["regime"] == "new" and before["rebate_87A"] and t.agricultural_income > 5000:
                continue  # the Act itself does this: see test_rebate_grows_just_above_twelve_lakh_with_farm_income
            assert after["net_tax"] >= before["net_tax"] - 4, (before["regime"], more, t.model_dump_json(exclude_defaults=True))


def test_more_deduction_never_means_more_tax(people):
    _, all_of_them = people
    for t in all_of_them:
        t = without_choices(t)
        less = changed(t, deductions=t.deductions.model_dump() | dict(section_80c=0))
        full = changed(t, deductions=t.deductions.model_dump() | dict(section_80c=150000))
        for without, with_it in pairs(compute(less), compute(full)):
            assert with_it["net_tax"] <= without["net_tax"] + 4, (without["regime"], t.model_dump_json(exclude_defaults=True))


def test_a_royalty_deduction_never_means_more_tax():
    rng = random.Random(44)
    for _ in range(150):
        t = with_minimum_tax(rng)
        claims = t.deductions.model_dump() | dict(claim_royalties_despite_minimum_tax=False)
        for without, with_it in pairs(compute(changed(t, deductions=claims | dict(section_80qqb=0, section_80rrb=0))), compute(changed(t, deductions=claims))):
            a, b = (r["net_tax"] + r["startup_share_tax_put_off"] for r in (without, with_it))
            assert b <= a + 4


def test_the_order_of_entries_does_not_matter(people):
    rng, all_of_them = people
    for t in all_of_them:
        t = paid_challans(t, rng)
        lists = {k: rng.sample(v, len(v)) for k, v in t.model_dump().items() if isinstance(v, list) and v}
        for a, b in pairs(compute(t), compute(changed(t, **lists))):
            assert abs(a["net_tax"] - b["net_tax"]) <= 2, (a["regime"], a["net_tax"], b["net_tax"], t.model_dump_json(exclude_defaults=True))


def test_paying_more_tds_never_costs_more(people):
    _, all_of_them = people
    for t in all_of_them:
        a_lot = 90000  # both amounts are above the limit at which TDS alone makes a return compulsory
        for a, b in pairs(compute(changed(t, tds_tcs=a_lot, tds_details=None) if isinstance(t, Itr2Taxpayer) else changed(t, tds_tcs=a_lot)),
                          compute(changed(t, tds_tcs=2 * a_lot, tds_details=None) if isinstance(t, Itr2Taxpayer) else changed(t, tds_tcs=2 * a_lot))):
            if a["interest_234A"] + a["interest_234B"] + a["interest_234C"] or b["net_tax"]:
                assert b["total_liability"] <= a["total_liability"]


def test_filing_later_never_costs_less(people):
    _, all_of_them = people
    for t in map(without_choices, all_of_them):
        cost = [{r["regime"]: r["total_liability"] for r in regimes(compute(changed(t, filing_date=d)))}
                for d in ("2026-07-31", "2026-08-01", "2026-09-01", "2026-12-31")]
        for regime in cost[0]:
            amounts = [c[regime] for c in cost if regime in c]
            assert amounts == sorted(amounts), (regime, t.model_dump_json(exclude_defaults=True))


def test_every_rupee_of_loss_is_accounted_for():
    rng = random.Random(43)
    for _ in range(150):
        t = with_gains(rng)
        for r in regimes(compute_itr2(t)):
            for name, amount in r["losses_set_off"].items():
                against = r["losses_set_off_against"].get(name)
                assert against is None or sum(against.values()) == amount
            assert all(v >= 0 for v in r["capital_gains"]["after_losses"].values())
            assert all(v >= 0 for v in r["losses_carried_forward"].values())
            gains = r["capital_gains"]["by_rate"]
            loss = -sum(v for v in gains.values() if v < 0)
            used = r["losses_set_off"].get("short_term_loss", 0) + r["losses_set_off"].get("long_term_loss", 0)
            left = r["losses_carried_forward"].get("short_term", 0) + r["losses_carried_forward"].get("long_term", 0)
            assert loss == used + left, (gains, r["losses_set_off"], r["losses_carried_forward"])


# Other kinds of return

def test_a_revised_return_with_nothing_changed_gives_the_same_tax(people):
    rng, all_of_them = people
    for t in all_of_them:
        t = changed(paid_challans(t, rng), filing_date="2026-07-31", self_assessment_tax=[])
        first = compute(t)
        same_day, late = (compute_revised_return(t, RevisedReturn(filing_date=d, original_regime="old")) for d in ("2026-07-31", "2027-02-10"))
        if not same_day["eligible"]:
            continue
        for a, b in pairs(first, same_day):
            assert (a["net_tax"], a["total_liability"], b["fee_234I"]) == (b["net_tax"], b["total_liability"], 0)
        for a, b in pairs(first, late):
            assert b["net_tax"] == a["net_tax"] and b["fee_234I"] in (1000, 5000) and b["total_liability"] > a["total_liability"]


def test_a_defective_return_corrected_without_changes_gives_the_same_tax(people):
    _, all_of_them = people
    for t in all_of_them:
        t = changed(t, filing_date="2026-07-15")
        again = compute_special_return(t, SpecialReturn(filed_under="139(9)", filing_date="2026-07-28", notice_or_order_date="2026-07-20",
                                                        reply_by="2026-08-04", earlier_regime="new"))
        for a, b in pairs(compute(t), again):
            assert (a["net_tax"], a["total_liability"]) == (b["net_tax"], b["total_liability"])


def test_updated_return_charges_exactly_the_tax_on_the_income_left_out(people):
    _, all_of_them = people
    checked = 0
    for t in all_of_them:
        t = changed(t, filing_date="2026-07-31", advance_tax=[], self_assessment_tax=[], relief_section_89=0)
        first = compute(t)
        r = first.get("new_regime", {})
        if not r.get("usable") or not r["tax_payable"] or sum(r["losses_carried_forward"].values() if "losses_carried_forward" in r else [0]):
            continue
        # the whole amount payable was paid with the first return
        paid = r["net_tax"] - r["tds_tcs"] + r["interest_234A"] + r["interest_234B"] + r["interest_234C"] + r["fee_234F"]
        earlier = EarlierReturn(filing_date="2026-07-31", regime="new", net_tax=r["net_tax"], interest_234a_paid=r["interest_234A"],
                                interest_234b_234c_paid=r["interest_234B"] + r["interest_234C"], fees_paid=r["fee_234F"],
                                minimum_tax_credit=r.get("minimum_tax_credit_earned", 0))
        now = dict(self_assessment_tax=[dict(paid_on="2026-07-31", amount=paid)])
        update = UpdatedReturn(filing_date="2027-10-01", earlier_return=earlier)
        same = compute_updated_return(changed(t, **now), update)  # nothing left out
        assert same["eligible"] and same["computation"]["total_payable"] == 0
        more = 3500000 if isinstance(t, Itr2Taxpayer) else 1500000
        fuller = with_sources(changed(t, **now), other=t.other_sources.other + more)
        result = compute_updated_return(fuller, update)
        if not result["eligible"]:
            assert type(t) is not Itr2Taxpayer, result["issues"]  # above the ITR-1 limit of Rs 50 lakh
            continue
        c = result["computation"]
        assert c["tax_due"] == pytest.approx(c["net_tax"] - r["net_tax"], abs=1) and c["tax_due"] > 0
        assert c["additional_tax"] == pytest.approx((c["tax_due"] + c["interest_due"]) * c["additional_tax_percent"] / 100, abs=1)
        assert c["total_payable"] == pytest.approx(c["tax_due"] + c["interest_due"] + c["additional_tax"], abs=6)
        checked += 1
    assert checked >= 5
