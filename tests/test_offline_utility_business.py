"""ITR-4 against the formulas of the department's offline utility (v1.2.5), on invented taxpayers: from what is typed to net tax, then interest and fees."""
import os
import random
import shutil
from datetime import date

import pytest

from prosperr.basis import as_on_portal
from prosperr.engine import compute_itr4
from tests.business_helpers import small, t4
from tests.invented_business import itr4_taxpayer
from tests.official_utility import offline, offline_itr4
from tests.test_interest_on_portal import ADVANCE, LATER

pytestmark = pytest.mark.skipif(not shutil.which("node"), reason="needs Node to run the utility's formulas")
ROUNDS = int(os.environ.get("ROUNDS", 300))
STATUSES = ("individual", "huf", "firm")


def usable_results(t) -> list:
    """Both regimes, or the one a firm has. A gross total income below zero is only shown differently."""
    with as_on_portal():
        result = compute_itr4(t)
    regimes = ("old_regime",) if t.status == "firm" else ("new_regime", "old_regime")
    return [r for r in (result.get(name) for name in regimes) if r and "net_tax" in r and r["gross_total_income"] > r["ltcg_112a_tax_free"]]


@pytest.mark.parametrize("status", STATUSES)
def test_itr4_matches(status):
    rng = random.Random(f"itr4 {status}")
    people = [t for t in (itr4_taxpayer(rng, status) for _ in range(ROUNDS)) if not "1965-04-02" <= str(t.date_of_birth) <= "1966-04-01"]
    pairs = [(t, r) for t in people for r in usable_results(t)]
    for (t, r), u in zip(pairs, offline.run([offline_itr4.case(t, r) for t, r in pairs])):
        found = offline_itr4.differences(r, u)
        assert not found, (found, r["regime"], t.model_dump_json(exclude_defaults=True))
    assert len(pairs) > ROUNDS * 0.8


def test_a_wrong_figure_is_noticed():
    t = t4(presumptive=dict(businesses=[small(10000000, declared_profit=1500000)]))
    r = usable_results(t)[0]
    [u] = offline.run([offline_itr4.case(t, r)])
    assert offline_itr4.differences(r, u) == {}
    assert offline_itr4.differences({**r, "net_tax": r["net_tax"] + 20}, u).keys() == {"net_tax"}


def _with_payments(rng, status: str):
    """(taxpayer, result in one regime) with advance tax and later payments on days around each limit."""
    filed = rng.choice(["2026-06-20", "2026-08-31", "2026-09-10", "2026-12-28"])
    t = itr4_taxpayer(rng, status).model_copy(update={"filing_date": date.fromisoformat(filed), "advance_tax": [], "tds_tcs": 0, "relief_section_89": 0})
    if not (first := usable_results(t)):
        return None
    tax = rng.choice(first)["net_tax"]
    tds = int(tax * rng.choice([0, 0, 0.2, 0.5, 0.9]))

    def paid(days, shares, most):
        return [dict(paid_on=d, amount=a) for d in rng.sample(days, rng.randrange(most)) if d <= filed and (a := int((tax - tds) * rng.choice(shares)))]
    facts = t.model_dump(exclude_unset=True) | dict(tds_tcs=tds, advance_tax=paid(ADVANCE, [0.05, 0.12, 0.13, 0.15, 0.31, 0.36, 0.45, 0.6], 5),
                                                  self_assessment_tax=paid(LATER, [0.1, 0.3, 0.7], 3))
    parts = [0] * 5
    parts[rng.randrange(5)] = facts["other_sources"].get("dividend", 0)
    facts["other_sources"]["dividend_by_period"] = parts
    t = type(t)(**facts)
    return (t, rng.choice(results)) if (results := usable_results(t)) else None


@pytest.mark.parametrize("status", STATUSES)
def test_itr4_interest_and_fee_match(status):
    """Presumptive income counts from March and other income from June: the portal's way, which the Act does not have (s.211(1)(b))."""
    rng = random.Random(f"interest {status}")
    pairs = [x for x in (_with_payments(rng, status) for _ in range(ROUNDS)) if x]
    for (t, r), u in zip(pairs, offline.interest([offline_itr4.interest_case(t, r) for t, r in pairs])):
        due, senior = r["net_tax"] - t.tds_tcs, str(t.date_of_birth) <= "1966-04-01"
        march = r["business"]["income_44AD"] + r["business"]["income_44ADA"]
        for line in ("234C", "234B", "234A", "234F"):
            if line == "234A" and (senior or 0 < due and (due < 10000 or r["advance_tax"] * 10 >= due * 9) and t.self_assessment_tax):
                continue  # as in test_interest_on_portal.py; and for anyone born before April 1966 it leaves 234B out of what a payment covers first
            if line == "234C" and r["income_taxed_at_slab_rates"] - march < t.other_sources.dividend:
                continue  # deductions eat into the dividend: it counts a part of it twice
            if line == "234F" and senior and status == "huf":
                continue  # it gives a family the higher exemption of an old person
            ours = r[("fee_" if line == "234F" else "interest_") + line]
            assert abs(ours - u[line]) <= 12, (line, ours, u, t.model_dump_json(exclude_defaults=True))


def test_other_income_beside_a_presumptive_business():
    """The Act: all tax by 15 March, so 1% of 1,97,600 less nothing paid. The portal adds 3% on 15%, 45% and 75% of the tax on the other income."""
    t = t4(presumptive=dict(businesses=[small(10000000, declared_profit=600000)]), other_sources=dict(other=1400000), filing_date="2026-08-20")
    act, [portal] = compute_itr4(t)["new_regime"], [r for r in usable_results(t) if r["regime"] == "new"]
    assert (act["total_income"], act["net_tax"], act["interest_234C"]) == (2000000, 208000, 2080)
    assert portal["interest_234C"] > act["interest_234C"] and any("15 March (s.211(1)(b))" in w for w in act["warnings"])


def test_what_only_people_can_claim():
    """A firm has no deduction for savings interest and no home of its own; a family has none for rent."""
    shop = dict(presumptive=dict(businesses=[small(10000000)]))
    firm = compute_itr4(t4(**shop, status="firm", other_sources=dict(savings_interest=20000)))["old_regime"]
    assert firm["total_income"] == 620000
    assert "cannot live in a house" in " ".join(compute_itr4(t4(**shop, status="firm", house_properties=[dict(kind="self_occupied")]))["issues"])
    family = compute_itr4(t4(**shop, status="huf", deductions=dict(rent_paid_80gg=120000)))["old_regime"]
    assert family["total_income"] == 600000 and any("80GG" in w for w in family["warnings"])
