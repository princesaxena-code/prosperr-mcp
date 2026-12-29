"""Results follow the Act where the department's portal does not, and a warning gives the portal's total: by hand, and against the cases of the
rule checker."""
import random
import re

import pytest

from prosperr.act_differences import ROUNDING
from prosperr.basis import as_on_portal
from prosperr.engine import compute_itr1, compute_itr2, compute_updated_return
from prosperr.models import EarlierReturn, UpdatedReturn
from rule_checker.__main__ import RESULTS
from rule_checker.compare import read
from rule_checker.rules import BY_ID
from rule_checker.rules.base import interest, itr1, itr2, sale
from tests.helpers import tp, tp2
from tests.invented import itr1_taxpayer
from tests.invented_gains import with_everything, with_gains, with_minimum_tax
from tests.test_consistency import paid_challans


def portal_total(r: dict) -> int | None:
    """The portal's total in the warning; None if there is no warning."""
    found = [w for w in r["warnings"] if w.startswith("Portal")]
    return int(re.search(r"by the Act, and Rs (\d+)", found[0])[1]) if found else None


NO_INTEREST = 5000000  # tax deducted, so that only the tax is compared


def gold(gain: int, slab: int) -> dict:
    return itr2("new", sales=[sale("other_asset", gain)], tds_tcs=NO_INTEREST, **interest(slab))


def test_rebate_with_a_gain():
    # Tax of 60,000 on 12 lakh and 12,500 on the gain. Income is 13 lakh, so no rebate. The portal rebates the 60,000.
    r = gold(100000, 1200000)
    assert (r["net_tax"], r["rebate_87A"], portal_total(r)) == (75400, 0, 13000)
    # Tax of 59,000 and 5,000: all but 30,000, the income above 12 lakh, is rebated.
    assert gold(40000, 1190000)["tax_after_rebate"] == 30000


def test_rebate_in_itr1_with_a_tax_free_gain():
    # 55,000 on 11.5 lakh. Total income of 12.5 lakh is 50,000 above the limit, and that much tax is left: 52,000 with cess.
    r = itr1("new", ltcg_112a=100000, **interest(1150000))
    assert (r["net_tax"], portal_total(r)) == (52000, 0) and any("Rule 12(1)(a)" in w for w in r["warnings"])


@pytest.mark.parametrize("r", [gold(100000, 1000000), gold(1000000, 2000000), itr1("new", **interest(1230000)), itr1("old", ltcg_112a=100000, **interest(1150000))])
def test_no_warning_when_both_agree(r):
    assert portal_total(r) is None


def test_minimum_tax_credit():
    # Income of 30 lakh: tax 7,12,500, minimum tax 5,55,000. The portal uses the whole credit.
    r = itr2("old", minimum_tax_credits=[dict(assessment_year="2024-25", amount=500000)], tds_tcs=NO_INTEREST, **interest(3000000))
    assert (r["minimum_tax_credit_used"], r["net_tax"], portal_total(r)) == (163800, 577200, 241000)


def test_family_pension():
    r = itr1("new", other_sources={"family_pension": 2400000})
    assert (r["other_sources"]["family_pension_deduction"], r["total_income"]) == (15000, 2385000) and "drafting slip" in str(r["warnings"])
    with as_on_portal():
        r = itr1("new", other_sources={"family_pension": 2400000})
    assert r["other_sources"]["family_pension_deduction"] == 25000


def test_paise_are_dropped_only_at_the_end():
    # Total income 12,00,120: 120 is left after the rebate, and 124.80 with cess. s.288B drops the paise, then rounds to 120.
    facts = dict(salaries=[], date_of_birth="1960-06-15", other_sources=dict(deposit_interest=1200120))
    r = compute_itr1(tp(0, **facts))["new_regime"]
    assert (r["net_tax"], r["tax_payable"]) == (125, 120)
    with as_on_portal():
        assert compute_itr1(tp(0, **facts))["new_regime"]["tax_payable"] == 130


def test_half_of_a_shared_rupee():
    t = tp2(1000000, other_sources=dict(deposit_interest=9), spouse_income_5a={})
    assert compute_itr2(t)["new_regime"]["total_income"] == 925000  # 9,25,004.50
    with as_on_portal():
        assert compute_itr2(t)["new_regime"]["total_income"] == 925010


@pytest.mark.parametrize("before, now", [(800000, 1100000), (1200000, 1100000)])
def test_updated_return_with_no_tax_before_or_after(before, now):
    def file(tds):
        earlier = EarlierReturn(filing_date="2026-07-20", regime="new", net_tax=0)
        return compute_updated_return(tp(0, salaries=[], tds_tcs=tds, other_sources=dict(other=now)), UpdatedReturn(filing_date="2027-06-10", earlier_return=earlier))
    r = file(0)
    assert r["eligible"] and r["computation"]["total_payable"] == 0 and "may not accept" in str(r["computation"]["warnings"])
    assert not file(5000)["eligible"]  # it would claim a refund


@pytest.mark.parametrize("rule", ["rebate_with_gains", "winnings", "unexplained_money", "minimum_tax_credit", "family_pension", "final_amount", "goa_couple",
                                  "instalments_with_gain", "losses_across", "updated_allowed"])
def test_every_case_of_the_law_reading_agent(rule):
    from rule_checker.compare import run
    outcomes = run(BY_ID[rule], read(RESULTS / "2025-26/answers", BY_ID[rule]))
    # Rupees with paise cannot be typed in, so one case of `final_amount` does not run.
    assert not [o for o in outcomes if not o.agrees and not o.problem]


@pytest.mark.parametrize("make", [itr1_taxpayer, with_gains, with_minimum_tax, with_everything])
def test_the_warning_gives_the_portals_total_and_a_reason(make):
    rng, warned = random.Random(f"portal {make.__name__}"), 0
    for _ in range(80):
        t = paid_challans(make(rng), rng)
        compute = compute_itr1 if make is itr1_taxpayer else compute_itr2
        ours = compute(t)
        with as_on_portal():
            portal = compute(t)
        for regime in ("new_regime", "old_regime"):
            a, b = ours[regime], portal[regime]
            if "total_liability" in a and "total_liability" in b:
                differs = abs(a["total_liability"] - b["total_liability"]) > ROUNDING
                assert portal_total(a) == (b["total_liability"] if differs else None)
                assert not differs or not any("works them out. . " in w for w in a["warnings"]), t.model_dump_json(exclude_defaults=True)
                warned += differs
    assert warned > 10
