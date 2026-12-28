"""The engine against the formulas of the department's offline utility (v1.2.5), from what is typed to net tax, on invented
taxpayers. Unlike the Excel utilities it shows its slab tax, 80D limits and order of loss set-off."""
import random
import shutil

import pytest

from prosperr.engine import compute_itr1, compute_itr2
from prosperr.itr2.source_models import INDIVIDUAL_ONLY
from tests.helpers import tp, tp2
from tests.invented import itr1_taxpayer, itr2_taxpayer
from tests.invented_gains import with_gains, with_minimum_tax
from tests.official_utility import offline, offline_itr1, offline_itr2

pytestmark = [pytest.mark.skipif(not shutil.which("node"), reason="needs Node to run the utility's formulas"), pytest.mark.usefixtures("portal")]


def both(result: dict) -> list:
    return [r for r in (result["new_regime"], result["old_regime"]) if "net_tax" in r]


def flat(kind: str, amount: int, **more) -> dict:
    return dict(flat_rate_income=[dict(kind=kind, amount=amount)], **more)


def gain(amount: int) -> list:
    return [dict(kind="other_asset", bought_on="2020-04-10", sold_on="2025-08-20", sale_price=amount, cost=0)]



def huf(rng):
    t = with_gains(rng)
    rows = [x for x in t.other_sources.flat_rate_income if x.kind not in INDIVIDUAL_ONLY]
    other = t.other_sources.model_copy(update={"family_pension": 0, "flat_rate_income": rows})
    return t.model_copy(update={"status": "huf", "salaries": [], "other_sources": other})


def non_resident(rng):
    """Without treaty rates, s.115AC, 115AD and 115E gains, and business trust dividend, which are not typed in."""
    t = with_gains(rng, resident=False)
    rows = [x for x in t.other_sources.flat_rate_income if x.kind != "dividend_business_trust"]
    return t.model_copy(update={"sales": [s.model_copy(update={"treaty": None, "special_section": None}) for s in t.sales],
                                "other_sources": t.other_sources.model_copy(update={"flat_rate_income": rows})})


def itr1_differences(people: list) -> list:
    pairs = [(t, r) for t in people for r in both(compute_itr1(t)) if not any("ITR-2" in issue for issue in r["issues"])]
    results = offline.run([offline_itr1.case(t, r) for t, r in pairs])
    return [(t, offline_itr1.differences(r, u)) for (t, r), u in zip(pairs, results)]


def itr2_results(people: list, our_set_off: bool = True) -> list:
    pairs = [(t, r) for t in people for r in both(compute_itr2(t))]
    return [(t, r, u) for (t, r), u in zip(pairs, offline.run([offline_itr2.case(t, r, our_set_off) for t, r in pairs]))]


def test_itr1_matches():
    rng, people = random.Random(1), []
    for _ in range(300):
        t = itr1_taxpayer(rng)
        # The two known differences, tested below: 80CCH outside the utility's birth dates, and turning 60 in the year.
        t = t.model_copy(update={"deductions": t.deductions.model_copy(update={"section_80cch": 0, "section_80cch_government": 0})})
        people += [] if "1965-04-02" <= str(t.date_of_birth) <= "1966-04-01" else [t]
    for t, found in itr1_differences(people):
        assert not found, (found, t.model_dump_json(exclude_defaults=True))


@pytest.mark.parametrize("make", [itr2_taxpayer, with_gains, with_minimum_tax, huf, non_resident])
def test_itr2_matches(make):
    """With our order of loss set-off typed in. Every line up to the surcharge matches for everyone."""
    rng, whole = random.Random(1), 0
    for t, r, u in itr2_results([make(rng) for _ in range(150)]):
        known = offline_itr2.known(t, r)
        found = {line: x for line, x in offline_itr2.differences(r, u).items() if line not in known}
        assert not found, (found, r["regime"], t.model_dump_json(exclude_defaults=True))
        whole += not known
    assert whole > 180


def test_our_order_of_loss_set_off_never_costs_more_than_the_utilitys():
    rng, cheaper = random.Random(11), 0
    for t, r, u in itr2_results([with_gains(rng) for _ in range(300)], our_set_off=False):
        if r["losses_set_off_against"] and not offline_itr2.known(t, r):
            saved = u[offline_itr2.LINES["net_tax"]] - r["net_tax"]
            assert saved > -6, t.model_dump_json(exclude_defaults=True)
            cheaper += saved > 6
    assert cheaper


def test_a_wrong_figure_is_noticed():
    (_, r, u), _ = itr2_results([tp2(6000000)])
    assert offline_itr2.differences(r, u) == {}
    assert offline_itr2.differences({**r, "surcharge": r["surcharge"] + 10}, u).keys() == {"surcharge"}


# Known differences. Each shows the utility's figure too, so a new version that changes it is noticed.
@pytest.mark.parametrize("regime, t, line, utility, ours", [
    # Marginal relief. Aged 80, new regime: the tax on Rs 50 lakh has the old regime's exemption. By hand: 1,000 more income, 300 more tax.
    ("new", tp2(5076000, date_of_birth="1940-06-15"), "surcharge", 0, 700),
    # The same for a non-resident aged 60, who has no higher exemption.
    ("old", tp2(5051000, date_of_birth="1960-06-15", residence="non_resident"), "surcharge", 0, 700),
    # And for a family whose head is 60.
    ("old", tp2(0, salaries=[], status="huf", date_of_birth="1962-11-17", other_sources=dict(other=5124190)), "surcharge", 84433, 86933),
    # Only winnings, with agricultural income: relief that is not due. By hand: tax with 37% is 2,39,07,837, under the limit of
    # 1,87,50,000 + 81,69,920.
    ("old", tp2(0, salaries=[], status="huf", agricultural_income=273564, other_sources=flat("online_games", 58169920)), "surcharge", 5801013, 6456861),
    # Rs 1 lakh at slab rates: tax on Rs 50 lakh leaves out the Rs 3 lakh of exemption that the gain uses. By hand: 10,000 less 1,250.
    ("new", tp2(0, salaries=[], other_sources=dict(deposit_interest=100000), sales=gain(4910000)), "surcharge", 47500, 8750),
    # Rs 23 lakh at slab rates: the 25% slab is not cut back to Rs 50 lakh. By hand: 61,000 less 25% of it.
    ("new", tp2(2375000, sales=gain(2761000)), "surcharge", 61000, 45750),
    # Unexplained income: all of it is kept in the Rs 50 lakh, and salary is left out. We leave out the highest rate first, as the Excel
    # utility does. The Act does not say. By hand: tax and surcharge of 13,80,000 at most, on tax of 12,60,000.
    ("new", tp2(5075000, other_sources=flat("unexplained", 300000)), "surcharge", 153000, 120000),
    # Relief at Rs 5 crore in the new regime, with other income above Rs 2 crore: s.2(5) table row 6 has none.
    ("new", tp2(20085000, sales=[dict(kind="listed_equity", term="long", sale_price=30000000, cost=0)]), "surcharge", 1404156, 1955906),
    # All slab income is dividend: the 15% limit is given to the tax on the lottery too, in the tax on Rs 5 crore.
    ("old", tp2(0, salaries=[], other_sources=flat("lottery", 40000000, dividend=10500000)), "surcharge", 2571875, 3444375),
    # New regime: 25% surcharge on a dividend taxed at a flat rate. FA 2026 s.2(4) table row 10 limits it to 15% for any dividend.
    ("new", tp2(30075000, other_sources=flat("gdr_dividend", 5000000)), "surcharge", 2270000, 2220000),
    ("new", tp2(0, salaries=[], residence="non_resident", other_sources=dict(dividend=30000000)), "surcharge", 1500000, 900000),
    # Dividend's share of the slab tax when there is agricultural income: the Act does not say how to split it.
    ("new", tp2(30075000, agricultural_income=500000, other_sources=dict(dividend=10000000)), "surcharge", 2636111, 2635500),
    # s.87A(b) proviso: the rebate is worked out before the relief on agricultural income. By hand: tax cannot exceed 12,50,000 - 12,00,000.
    ("new", tp2(1325000, agricultural_income=300000), "tax_after_rebate", 35000, 50000),
    # Start-up shares: the tax on unexplained income is counted twice when their share of the surcharge is worked out.
    ("new", tp2(3075000, startup_shares=dict(value_taxed_this_year=1000000), other_sources=flat("unexplained", 3000000)),
     "startup_share_tax_put_off", 168358, 183040)])
def test_known_differences_in_itr2(regime, t, line, utility, ours):
    r, u = next((r, u) for _, r, u in itr2_results([t]) if r["regime"] == regime)
    assert line in offline_itr2.known(t, r)
    mine, theirs = offline_itr2.differences(r, u)[line]
    assert (round(theirs), mine) == (utility, ours)


def test_known_differences_in_itr1():
    agniveer = dict(salaries=[dict(gross_salary=1000000, basic_plus_da=600000, employer_category="central_government")],
                    deductions=dict(section_80cch=50000))
    outside, inside = (itr1_differences([tp(**agniveer, date_of_birth=day)])[1][1] for day in ("1998-06-15", "2003-06-15"))
    # The utility allows 80CCH only for birth dates from 1999 to 2009. s.80CCH has no such condition.
    assert outside["80CCH"] == (50000, 0) and not inside
    # Someone who turns 60 in the year is a senior citizen, so 80TTB applies and 80TTA does not. The utility lets them pick.
    turned_60 = tp(1000000, date_of_birth="1965-06-15", other_sources=dict(savings_interest=8000))
    assert itr1_differences([turned_60])[1][1]["80TTA"] == (0, 8000)
