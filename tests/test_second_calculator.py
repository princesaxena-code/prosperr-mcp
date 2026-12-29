"""The engine against second calculations written from the Act: see tests/second_calculator/. For a longer run: ROUNDS=20 pytest tests/test_second_calculator.py"""
import os
import random
from itertools import product

import pytest

from prosperr.itr2.compute import income_and_tax
from prosperr.itr2.gains import capital_gains
from prosperr.itr2.residence import Stay, residential_status
from prosperr.itr2.sale_models import Sale
from prosperr.models import Taxpayer
from prosperr.original import compute_itr1
from prosperr.years import FILES, in_year
from tests.helpers import tp2
from tests.second_calculator import itr1, set_off
from tests.second_calculator.people import DONATIONS, itr1_person
from tests.second_calculator.sales import random_sale

ROUNDS = int(os.environ.get("ROUNDS", 1))
YEARS = pytest.mark.parametrize("year", FILES)
LINES = ("gross_total_income", "income_taxed_at_slab_rates", "total_income", "tax_after_rebate", "cess", "net_tax", "interest_234A", "interest_234B",
         "interest_234C", "fee_234F", "balance", "loss_to_carry")


def _both(p: dict, regime: str) -> tuple[dict, dict]:
    """The second calculation and the engine's. A line is None if the income is too high for ITR-1."""
    with in_year(p["income_year"]):
        theirs, r = itr1.compute(p, regime), compute_itr1(Taxpayer(**p))[f"{regime}_regime"]
    ours = r | {"balance": r["tax_payable"] - r["refund"] if "refund" in r else None, "loss_to_carry": any("carried forward" in x for x in r["issues"])}
    return {k: theirs.get(k) for k in LINES}, {k: ours.get(k) for k in LINES}


@YEARS
@pytest.mark.parametrize("seed", range(3))
def test_itr1_with_interest_and_fees(seed, year):
    rng, full = random.Random(f"second itr1 {seed}"), 0
    for _ in range(600 * ROUNDS):
        p = itr1_person(rng, year)
        for regime in ("new", "old"):
            theirs, ours = _both(p, regime)
            if theirs != ours and any(p["deductions"][k] for k in (*DONATIONS, "rent_paid_80gg")):
                # The engine settles 80G and 80GG in whole rupees, which can move the income by one step of Rs 10. Compare the rest without them.
                assert all(abs(theirs[k] - ours[k]) <= 10 for k in ("total_income", "income_taxed_at_slab_rates")), p
                p["deductions"] |= dict.fromkeys((*DONATIONS, "rent_paid_80gg"), 0)
                theirs, ours = _both(p, regime)
            assert theirs == ours, p
            full += theirs["net_tax"] is not None
    assert full > 900 * ROUNDS


@YEARS
@pytest.mark.parametrize("seed", range(3))
def test_gain_and_exemptions_on_a_sale(seed, year):
    rng, exempted = random.Random(f"second sales {seed}"), 0
    for _ in range(4000 * ROUNDS):
        with in_year(year):
            facts, pool, gain, ignored = random_sale(rng, int(year[:4]))
            g = capital_gains([Sale(**facts)], [], [], True, [])
        assert (g.pools, g.tax_to_ignore) == ({pool: gain}, ignored), facts
        exempted += any(g.lines[0]["exemptions"].values())
    assert exempted > 200 * ROUNDS


@YEARS
@pytest.mark.parametrize("seed", range(3))
def test_no_free_split_of_losses_is_cheaper(seed, year):
    """Very rarely one is, by a small amount: docs/itr2_scenarios.md, "Choices the engine makes". A normal run allows none."""
    rng, checked, dearer = random.Random(f"second set-off {seed}"), 0, []
    for _ in range(150 * ROUNDS):
        case = set_off.random_case(rng)
        if any(case["losses"].values()):
            with in_year(year):
                ours, lowest = income_and_tax(tp2(**set_off.taxpayer(case, year)), case["regime"])[0]["net_tax"], set_off.lowest_tax(rng, case)
            checked += 1
            if ours > lowest + 20:  # rupees of rounding
                dearer.append((ours - lowest, case))
    assert checked > 100 * ROUNDS and len(dearer) <= checked / 1000 and all(more < 5000 for more, _ in dearer), dearer


def _status_by_law(s: Stay) -> str:
    """s.6, clause by clause."""
    seldom_here = s.non_resident_years_in_last_10 >= 9 or s.days_in_last_7_years <= 729  # s.6(6)(a), (b)
    if s.status == "huf":
        return "non_resident" if s.managed_wholly_abroad else "not_ordinarily_resident" if seldom_here else "resident"
    high, citizen, visitor = s.income_except_foreign > 1500000, s.nationality == "citizen", s.nationality != "other" and s.lives_abroad_and_visited
    days = 182 if citizen and s.left_for_work_abroad else (120 if high else 182) if visitor else 60  # Explanation 1
    if s.days_this_year >= 182 or s.days_in_last_4_years >= 365 and s.days_this_year >= days:
        by_visit = visitor and high and 120 <= s.days_this_year < 182  # s.6(6)(c)
        return "not_ordinarily_resident" if seldom_here or by_visit else "resident"
    return "not_ordinarily_resident" if citizen and high and not s.taxed_in_another_country else "non_resident"  # s.6(1A), 6(6)(d)


def test_residential_status_at_every_limit():
    yes_no = (False, True)
    for days, (four, seven), abroad, nation, left, visited, income, taxed in product(
            (0, 59, 60, 119, 120, 181, 182, 365), ((364, 729), (364, 730), (365, 729), (365, 730), (1400, 2500)), (0, 8, 9, 10),
            ("citizen", "indian_origin", "other"), yes_no, yes_no, (1500000, 1500001), yes_no):
        if left and nation != "citizen":
            continue
        for more in (dict(status="individual"), dict(status="huf"), dict(status="huf", managed_wholly_abroad=True)):
            s = Stay(days_this_year=days, days_in_last_4_years=four, days_in_last_7_years=seven, non_resident_years_in_last_10=abroad, nationality=nation,
                     left_for_work_abroad=left, lives_abroad_and_visited=visited, income_except_foreign=income, taxed_in_another_country=taxed, **more)
            assert residential_status(s)["residence"] == _status_by_law(s), s
