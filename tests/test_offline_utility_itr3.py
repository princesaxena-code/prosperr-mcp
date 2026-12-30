"""ITR-3 against the formulas of the department's offline utility (v1.2.5), on invented taxpayers: from what is typed to net tax, then interest and fees."""
import os
import random
import shutil
from functools import partial

import pytest

from prosperr.basis import as_on_portal
from prosperr.engine import compute_itr3
from tests.business_helpers import new3, old3, shop, small, t3, warned
from tests.invented_business import itr3_taxpayer, with_units
from tests.official_utility import offline, offline_itr3
from tests.test_interest_on_portal import ADVANCE, LATER, SOLD_ON
from tests.test_offline_utility import huf, non_resident

pytestmark = pytest.mark.skipif(not shutil.which("node"), reason="needs Node to run the utility's formulas")
ROUNDS = int(os.environ.get("ROUNDS", 300))
PEOPLE = {"individual": itr3_taxpayer, "huf": partial(itr3_taxpayer, make=huf), "non_resident": partial(itr3_taxpayer, make=non_resident), "units": with_units}


def on_portal(t) -> list:
    with as_on_portal():
        result = compute_itr3(t)
    return [r for name in ("new_regime", "old_regime") if "net_tax" in (r := result.get(name, {}))]


def compared(kind: str, our_set_off: bool) -> list:
    rng = random.Random(f"itr3 {kind} {our_set_off}")
    pairs = [(t, r) for t in (PEOPLE[kind](rng) for _ in range(ROUNDS)) for r in on_portal(t)]
    assert len(pairs) > ROUNDS
    return [(t, r, u) for (t, r), u in zip(pairs, offline.run([offline_itr3.case(t, r, our_set_off) for t, r in pairs]))]


@pytest.mark.parametrize("kind", PEOPLE)
def test_itr3_matches(kind):
    for t, r, u in compared(kind, our_set_off=True):
        found = {line: x for line, x in offline_itr3.differences(r, u).items() if line not in offline_itr3.known(t, r)}
        assert not found, (found, r["regime"], t.model_dump_json(exclude_defaults=True))


def test_never_dearer_than_the_utilitys_own_order_of_losses():
    cheaper, field = 0, offline_itr3.LINES["net_tax"]
    for t, r, u in compared("individual", our_set_off=False):
        if "net_tax" not in offline_itr3.known(t, r):
            assert r["net_tax"] <= u[field] + 6, (r["net_tax"], u[field], r["regime"], t.model_dump_json(exclude_defaults=True))
            cheaper += r["net_tax"] < u[field] - 6
    assert cheaper


def test_a_wrong_figure_is_noticed():
    t = t3(businesses=[shop(2500000)], filing_date="2026-08-20")
    r = on_portal(t)[0]
    [u] = offline.run([offline_itr3.case(t, r, True)])
    assert offline_itr3.differences(r, u) == {}
    assert offline_itr3.differences({**r, "net_tax": r["net_tax"] + 20}, u).keys() == {"net_tax"}


def _with_payments(rng):
    """(taxpayer, result in one regime, 20% gains by period, 12.5% gains by period)"""
    filed = rng.choice(["2026-07-31", "2026-08-31", "2026-09-10", "2026-11-21", "2026-11-25", "2026-12-28"])
    short, long, dividend, sales = [0] * 5, [0] * 5, [0] * 5, []
    if rng.random() < 0.5:
        i, gain, is_short = rng.randrange(5), rng.randrange(100000, 3000000, 1000), rng.random() < 0.5
        (short if is_short else long)[i] = gain
        sales = [dict(kind="listed_equity" if is_short else "other_asset", bought_on="2025-04-10" if is_short else "2020-04-10", sold_on=SOLD_ON[i], sale_price=gain, cost=0)]
    else:
        dividend[rng.randrange(5)] = rng.randrange(50000, 600000, 1000)
    turnover = rng.randrange(1000000, 20000000, 1000)
    facts = dict(date_of_birth=rng.choice(["1990-06-15"] * 4 + ["1960-05-05", "1940-05-05"]), filing_date=filed, sales=sales,
                 businesses=[shop(rng.randrange(600000, 9000000, 1000))], other_sources=dict(other=rng.randrange(0, 900000, 1000), dividend=sum(dividend), dividend_by_period=dividend),
                 firms=[dict(name="f", interest=50000, firm_is_audited=rng.random() < 0.5)] if rng.random() < 0.3 else [],
                 presumptive=dict(businesses=[small(turnover, declared_profit=turnover // 5)]) if rng.random() < 0.4 else {},
                 audit=dict(required_by_other_law=rng.random() < 0.3, transfer_pricing_report=rng.random() < 0.15))
    regime = rng.choice([0, 1])
    tax = on_portal(t3(**facts))[regime]["net_tax"]
    tds = int(tax * rng.choice([0, 0, 0.2, 0.5, 0.9]))

    def paid(days, shares, most):
        return [dict(paid_on=d, amount=a) for d in rng.sample(days, rng.randrange(most)) if d <= filed and (a := int((tax - tds) * rng.choice(shares)))]
    t = t3(**facts, tds_tcs=tds, advance_tax=paid(ADVANCE, [0.05, 0.12, 0.13, 0.15, 0.31, 0.36, 0.45, 0.6], 5), self_assessment_tax=paid(LATER, [0.1, 0.3, 0.7], 3))
    return t, on_portal(t)[regime], short, long


def test_itr3_interest_and_fee_match():
    people = [_with_payments(random.Random(f"itr3 interest {i}")) for i in range(ROUNDS)]
    assert {r["due_date"] for _, r, _, _ in people} == {"2026-08-31", "2026-11-21", "2026-11-30"}
    for (t, r, _, _), u in zip(people, offline.interest([offline_itr3.interest_case(*x) for x in people])):
        due = r["net_tax"] - t.tds_tcs
        for line in offline.LINES:
            if line == "234A" and 0 < due and (due < 10000 or r["advance_tax"] * 10 >= due * 9) and t.self_assessment_tax:
                continue  # as in test_interest_on_portal.py
            # Tax paid early in November also covers, in the utility, the fee and interest that arise only after the 21st: 1% of them more or less in December.
            early = r["due_date"] == "2026-11-21" and line in ("234A", "234B") and any(str(p.paid_on) == "2026-11-05" for p in t.self_assessment_tax)
            near = 4 + (r["fee_234F"] + r["interest_234A"]) // 100 * early
            ours = r[("fee_" if line == "234F" else "interest_") + line]
            assert abs(ours - u[line]) <= near, (line, ours, u, r["due_date"], r["regime"], t.model_dump_json(exclude_defaults=True))


def test_tax_paid_in_november_by_the_audit_due_date():
    """Due on 21 November. All the tax paid on 5 November leaves nothing for s.234A; paid a day late, the whole month is charged."""
    def late_interest(paid_on):
        facts = dict(date_of_birth="1990-06-15", businesses=[shop(3000000)], audit=dict(required_by_other_law=True), filing_date="2026-12-10")
        return new3(**facts, self_assessment_tax=[dict(paid_on=paid_on, amount=900000)])["interest_234A"]
    assert late_interest("2026-11-05") == 0 < late_interest("2026-11-22")


def test_deductions_on_unit_profits_when_losses_use_up_the_business():
    """s.10AA goes up to the total income by the Act. The portal stops at the business profit left after losses, and the warning says so."""
    facts = dict(salaries=[dict(gross_salary=3000000)], businesses=[shop(1000000)], filing_date="2026-07-20",
                 sez_units=[dict(began_on="2017-06-01", profit=1000000, export_turnover=100, total_turnover=100)],
                 depreciation_brought_forward=[dict(assessment_year="2020-21", amount=1000000)])
    act, portal = old3(**facts), on_portal(t3(**facts))[1]
    assert act["deductions_chapter_via"]["10AA"] and act["deductions_chapter_via"]["total_allowed"] > portal["deductions_chapter_via"]["total_allowed"]
    assert warned(act, "s.10AA(1)")


def test_savings_interest_used_up_by_a_loss_gives_no_deduction():
    """80TTA is for interest in the gross total income. A business loss first goes against other income, so interest is kept while there is any."""
    interest = dict(other_sources=dict(savings_interest=10000))
    assert old3(businesses=[shop(-500000)], **interest)["deductions_chapter_via"]["total_allowed"] == 0
    enough = old3(businesses=[shop(-500000)], other_sources=dict(savings_interest=10000, other=900000))
    assert enough["deductions_chapter_via"]["80TTA"] == 10000


def test_a_family_has_no_deduction_for_rent():
    family = old3(status="huf", businesses=[shop(900000)], deductions=dict(rent_paid_80gg=120000))
    assert family["total_income"] == 900000 and warned(family, "80GG")
    assert new3(status="huf", businesses=[shop(900000)])["total_income"] == 900000
