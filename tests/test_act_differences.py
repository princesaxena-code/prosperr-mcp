"""Warnings where the utility's figure stays but the Act could give another: worked out by hand, and against the cases of the rule checker."""
import re

import pytest

from rule_checker.__main__ import HERE
from rule_checker.compare import read
from rule_checker.rules import BY_ID
from rule_checker.rules.base import interest, itr1, itr2, sale


def warned(r: dict, about: str) -> list[int]:
    """The rupee figures in the warning; none if there is no such warning."""
    found = [w for w in r["warnings"] if w.startswith(about)]
    return [int(x) for x in re.findall(r"Rs (\d+)", found[0])] if found else []


def gold(gain: int, slab: int) -> dict:
    return itr2("new", sales=[sale("other_asset", gain)], **interest(slab))


def test_rebate_with_a_gain():
    # Tax of 60,000 on 12 lakh and 12,500 on the gain. The utility rebates the 60,000. By the Act income is 13 lakh, so no rebate.
    r = gold(100000, 1200000)
    assert r["net_tax"] == 13000 and warned(r, "Rebate") == [13000, 12, 75400, 62400]  # 12 is from "Rs 12 lakh"


def test_rebate_in_itr1_with_a_tax_free_gain():
    # 55,000 on 11.5 lakh. Total income of 12.5 lakh is 50,000 above the limit, and that much tax is left: 52,000 with cess.
    r = itr1("new", ltcg_112a=100000, **interest(1150000))
    assert r["net_tax"] == 0 and 52000 in warned(r, "Rebate")


@pytest.mark.parametrize("r", [gold(100000, 1000000), gold(1000000, 2000000), itr1("new", **interest(1230000)), itr1("old", ltcg_112a=100000, **interest(1150000))])
def test_no_rebate_warning_when_both_agree(r):
    assert not warned(r, "Rebate")


@pytest.mark.parametrize("rule", ["rebate_with_gains", "winnings"])
def test_rebate_warning_gives_the_figure_of_the_law_reading_agent(rule):
    seen = 0
    for case in read(HERE / "answers", BY_ID[rule]).cases:
        f = case.inputs
        if rule == "winnings":
            r = itr2("new", other_sources=dict(other=f["interest_income"], flat_rate_income=[dict(kind=f["kind"], amount=f["winnings"])]))
        elif f["regime"] == "new":
            kind = dict(kind="other_asset") if f["gain_kind"] == "long_term_gold" else dict(kind="listed_equity")
            start = dict(bought_on="2025-06-01") if f["gain_kind"] == "short_term_shares" else {}
            r = itr2("new", sales=[sale(**kind, price=f["gain"], **start)], **interest(f["interest_income"]))
        else:
            continue
        if r["tax_after_rebate"] != case.expected:
            assert any(abs(x - case.expected * 1.04) <= 1 for x in warned(r, "Rebate")), case
            seen += 1
        else:
            assert not warned(r, "Rebate"), case
    assert seen == 4


def test_minimum_tax_credit():
    """Checked with every old-regime case of the agent: the engine uses the utility's figure and names the Act's."""
    seen = 0
    for case in read(HERE / "answers", BY_ID["minimum_tax_credit"]).cases:
        f = case.inputs
        r = itr2(f["regime"], minimum_tax_credits=[dict(assessment_year=f["credit_from"], amount=f["credit"])], **interest(f["interest_income"]))
        if r["minimum_tax_credit_used"] != case.expected:
            assert case.expected in warned(r, "Minimum tax credit"), case
            seen += 1
        else:
            assert not warned(r, "Minimum tax credit"), case
    assert seen == 8


def test_family_pension():
    def pension(regime, amount): return itr1(regime, other_sources={"family_pension": amount})
    assert warned(pension("new", 90000), "Family pension") == [25000, 25000, 15000]
    assert not warned(pension("new", 45000), "Family pension") and not warned(pension("old", 90000), "Family pension")
