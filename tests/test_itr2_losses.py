"""ITR-2 set-off and carry forward of losses, scenarios 19 to 21. Expected figures are worked out by hand from the Act."""
import random

import pytest

from prosperr.itr2 import set_off_order
from prosperr.itr2.heads import income_by_head
from prosperr.itr2.tax import Person
from prosperr.tax import age_during_year
from tests.helpers import new2, old2, tp2
from tests.invented_gains import with_gains

SOLD = "2025-08-01"


def gain(kind, amount, long=False):
    bought = "2020-01-01" if long else "2025-07-01"
    return dict(kind=kind, bought_on=bought, sold_on=SOLD, sale_price=max(0, amount), cost=max(0, -amount))


def earlier(year, on_time=True, **kw):
    return dict(assessment_year=year, return_filed_on_time=on_time, **kw)


def left(r):
    return {k: v for k, v in r["capital_gains"]["after_losses"].items() if v}


def test_long_term_loss_only_against_long_term_gain():
    r = new2(tp2(1000000, sales=[gain("other_asset", -300000, True), gain("listed_equity", 200000), gain("listed_equity", 100000, True)]))
    assert left(r) == {"short_term_111A": 200000} and r["losses_carried_forward"]["long_term"] == 200000


def test_short_term_loss_against_any_gain_but_no_other_income():
    r = new2(tp2(1000000, sales=[gain("other_asset", -300000), gain("listed_equity", 200000, True)]))
    assert left(r) == {} and r["losses_carried_forward"]["short_term"] == 100000 and r["gross_total_income"] == 925000


def test_loss_goes_where_it_saves_most():
    # Income of 30 lakh is taxed at 30% at the top, so the loss goes against the slab-rate gain, not the 20% or 12.5% ones.
    sales = [gain("listed_equity", -100000), gain("other_asset", 100000), gain("listed_equity", 300000), gain("unlisted_shares", 100000, True)]
    r = new2(tp2(3000000, sales=sales))
    assert left(r) == {"short_term_slab": 100000, "short_term_111A": 200000, "long_term_112": 100000}  # same rate first
    earlier_loss = [earlier("2024-25", short_term=100000)]
    r = new2(tp2(3000000, sales=sales[1:], losses_brought_forward=earlier_loss))
    assert r["losses_set_off_against"]["earlier_short_term_loss"] == {"short_term_slab": 100000}
    # With salary of 5 lakh the slab-rate gain is taxed at 5% and has a rebate, so the 20% gain takes the loss.
    r = new2(tp2(500000, sales=sales[1:], losses_brought_forward=earlier_loss))
    assert r["losses_set_off_against"]["earlier_short_term_loss"] == {"short_term_111A": 100000}


def test_house_loss_can_go_against_gains():
    # Salary is within the exemption after the standard deduction. A non-resident cannot use the rest of the exemption against
    # gains, so the loss goes against the 20% gain.
    r = old2(tp2(300000, residence="non_resident", sales=[gain("listed_equity", 500000)], house_properties=[dict(kind="self_occupied", loan_interest=200000)]))
    assert r["losses_set_off_against"]["house_property_loss"] == {"short_term_111A": 200000}


def test_worked_case_of_both_losses():
    # Rs 2 lakh short-term loss, then Rs 50,000 of an earlier long-term loss, against a long-term gain of Rs 4 lakh.
    r = new2(tp2(1500000, sales=[gain("listed_equity", -200000), gain("listed_equity", 400000, True)],
                 losses_brought_forward=[earlier("2022-23", long_term=50000)]))
    assert (r["total_income"], r["net_tax"]) == (1575000, 100750)


# Earlier years (s.71B, 74, 74A, 80)

def test_oldest_loss_first_and_eight_years():
    r = new2(tp2(1000000, sales=[gain("other_asset", 150000, True)], losses_brought_forward=[
        earlier("2020-21", long_term=100000), earlier("2018-19", long_term=100000), earlier("2024-25", long_term=100000)]))
    assert r["earlier_losses_carried_forward"] == {"long_term": {"2020-21": 50000, "2024-25": 100000}}


def test_unused_loss_of_the_eighth_year_expires():
    r = new2(tp2(1000000, losses_brought_forward=[earlier("2018-19", short_term=100000), earlier("2019-20", short_term=70000)]))
    assert r["earlier_losses_carried_forward"] == {"short_term": {"2019-20": 70000}}


def test_loss_of_a_late_return_is_lost_but_not_a_house_loss():
    r = old2(tp2(1000000, sales=[gain("other_asset", 150000, True)], house_properties=[dict(kind="let_out", annual_rent=100000)],
                 losses_brought_forward=[earlier("2023-24", False, long_term=100000, house_property=50000)]))
    assert left(r) == {"long_term_112": 150000} and r["losses_set_off"] == {"earlier_house_property_loss": 50000}
    assert any("filed late" in w for w in r["warnings"])


def test_this_years_loss_needs_a_return_on_time():
    t = tp2(1000000, sales=[gain("other_asset", -150000)])
    assert new2(t)["losses_carried_forward"]["short_term"] == 150000
    late = new2(t.model_copy(update={"filing_date": t.filing_date.replace(month=8)}))
    assert late["losses_carried_forward"]["short_term"] == 0 and "cannot be carried forward" in late["warnings"][0]


def test_earlier_house_loss_only_against_house_income():
    houses = [dict(kind="let_out", annual_rent=100000)]  # 70,000 after 30%
    r = old2(tp2(1000000, house_properties=houses, losses_brought_forward=[earlier("2022-23", house_property=200000)]))
    assert r["losses_set_off"] == {"earlier_house_property_loss": 70000}
    assert r["earlier_losses_carried_forward"] == {"house_property": {"2022-23": 130000}}
    # The new regime does not allow the part that came from own-use home loan interest (s.115BAC(2)(ii)(a)).
    r = new2(tp2(1000000, house_properties=houses, losses_brought_forward=[earlier("2022-23", house_property=200000, from_own_use_interest=160000)]))
    assert r["losses_set_off"] == {"earlier_house_property_loss": 40000}


def test_race_horse_loss_lasts_four_years_and_stays_with_race_horses():
    o = dict(race_horse_receipts=100000, race_horse_expenses=40000)
    r = new2(tp2(1000000, other_sources=o, losses_brought_forward=[earlier("2021-22", race_horses=30000), earlier("2022-23", race_horses=80000)]))
    assert r["losses_set_off"] == {"earlier_race_horses_loss": 60000}
    assert r["earlier_losses_carried_forward"] == {}  # AY 2022-23 is the fourth year, so the rest expires
    r = new2(tp2(1000000, other_sources=dict(race_horse_receipts=10000, race_horse_expenses=40000)))
    assert (r["gross_total_income"], r["losses_carried_forward"]["race_horses"]) == (925000, 30000)


@pytest.mark.parametrize("regime, set_off", [(old2, 200000), (new2, 0)])
def test_house_loss_limit_with_gains(regime, set_off):
    r = regime(tp2(1000000, sales=[gain("other_asset", 500000)], house_properties=[dict(kind="let_out", annual_rent=100000, loan_interest=570000)]))
    assert r["house_property_loss_set_off"] == set_off


def test_house_loss_against_winnings_but_not_crypto():
    """s.58(4) bars only expenditure and allowances from winnings; s.115BBH(2) bars every loss."""
    r = old2(tp2(0, salaries=[], crypto_sales=[dict(sale_price=100000)], other_sources=dict(flat_rate_income=[dict(kind="lottery", amount=100000)]),
                 house_properties=[dict(kind="self_occupied", loan_interest=200000)]))
    assert r["total_income"] == 100000 and r["losses_carried_forward"]["house_property"] == 100000
    assert r["losses_set_off_against"] == {"house_property_loss": {"lottery": 100000}} and list(r["tax_at_special_rates"]) == ["crypto"]


@pytest.mark.parametrize("kind, used", [("lottery", True), ("online_games", False), ("unexplained", False)])
def test_loss_from_other_sources_against_income_at_a_flat_rate(kind, used):
    # Machinery let at a loss of 60,000, and no other income. Tax of 30% on 40,000 of the winnings.
    r = new2(tp2(0, salaries=[], other_sources=dict(machinery_rent=40000, machinery_rent_expenses=100000, flat_rate_income=[dict(kind=kind, amount=100000)])))
    assert r["tax_at_special_rates"][kind]["income"] == (40000 if used else 100000)
    assert not used or r["net_tax"] == 12480


def test_losses_go_against_the_winnings_first_and_the_instalments_know_it():
    # Salary of 10 lakh is taxed at 20% at most, winnings at 30%.
    winnings = dict(flat_rate_income=[dict(kind="lottery", amount=300000, received_on="2025-08-01")])
    t = tp2(1050000, other_sources=winnings, house_properties=[dict(kind="self_occupied", loan_interest=200000)])
    r = old2(t)
    assert r["losses_set_off_against"] == {"house_property_loss": {"lottery": 200000}} and r["net_tax"] == 148200  # 1,12,500 + 30,000, and cess
    assert "lottery" not in r["capital_gains"]["after_losses"]
    assert any(w.startswith("Portal") and "s.58(4)" in w for w in r["warnings"])


def test_no_random_order_of_set_off_beats_the_one_chosen():
    """Tries random orders, in random steps, against the order the engine picked."""
    rng, checked = random.Random(3), 0
    for _ in range(60):
        t = with_gains(rng)
        for regime in ("new", "old"):
            heads, person = income_by_head(t, regime, []), Person(age_during_year(t.date_of_birth))
            best = set_off_order.cheapest(t, heads, regime, person)
            pools = [pool for pool, amount in heads.gains.items() if amount > 0 and pool != "short_term_slab"] + ["slab"]
            for _ in range(20 if any(best.losses.set_off.values()) else 0):
                steps = [(rng.choice(pools), rng.randrange(1, rng.choice([50000, 3000000]))) for _ in range(rng.randrange(5))]
                order = rng.sample(pools, len(pools))
                other = set_off_order.outcome(t, heads, regime, person, [*steps, *((pool, None) for pool in order)])
                assert best.tax <= other.tax + 3  # rupees of rounding
                checked += 1
    assert checked > 1000


def test_old_rebate_covers_short_term_share_gains_but_not_112a():
    # Rs 5 lakh is left. On Rs 3,12,500 of short-term gain, tax is 20% of 62,500: just the rebate of 12,500. The rest is better left as s.112A gain,
    # with 12.5% on 62,500. Bringing that gain down to the tax-free 1.25 lakh instead would cost 12,500.
    r = old2(tp2(0, salaries=[], sales=[gain("listed_equity", 500000), gain("listed_equity", 500000, True)],
                 losses_brought_forward=[earlier("2024-25", short_term=500000)]))
    assert left(r) == pytest.approx({"short_term_111A": 312500, "long_term_112A": 187500}, abs=5) and r["tax_after_rebate"] == 7813


def test_farm_income_can_make_it_cheaper_to_stay_just_above_the_rebate_limit():
    # Rs 12,00,000 with Rs 4 lakh from farming: tax 1,20,000 - 20,000, less the rebate of at most 60,000. At Rs 12,00,010, s.87A leaves only Rs 10 of
    # tax. So Rs 10 of the short-term loss goes against the long-term gain, and Rs 10 of the long-term loss is carried forward.
    r = new2(tp2(1075000, agricultural_income=400000, sales=[gain("other_asset", 400000), gain("other_asset", 300000, True)],
                 losses_brought_forward=[earlier("2024-25", short_term=200000, long_term=300000)]))
    assert (r["total_income"], r["net_tax"], r["earlier_losses_carried_forward"]) == (1200010, 10, {"long_term": {"2024-25": 10}})


def test_home_loan_loss_split_between_a_share_gain_and_salary():
    # Rs 1,87,411 of s.112A gain: only Rs 62,411 of the loss is worth using there. The rest saves 20% on salary.
    r = old2(tp2(1100000, sales=[gain("listed_equity", 187411, True)], house_properties=[dict(kind="self_occupied", loan_interest=200000)]))
    assert r["losses_set_off_against"]["house_property_loss"] == {"other_heads": 200000}  # 30% bracket: all of it against salary
    r = old2(tp2(550000, sales=[gain("listed_equity", 187411, True)], house_properties=[dict(kind="self_occupied", loan_interest=200000)]))
    assert r["losses_set_off_against"]["house_property_loss"] == {"long_term_112A": 62411, "other_heads": 137589}  # 5% bracket


# ---- interest that losses have used up: s.80TTA(1) and 80TTB(1) allow only interest that the gross total income includes

@pytest.mark.parametrize("born, section, limit", [("1990-06-15", "80TTA", 10000), ("1950-06-15", "80TTB", 50000)])
def test_no_deduction_for_interest_that_its_costs_used_up(born, section, limit):
    """Salary 15,00,000 less 50,000. Interest 50,000 less costs of 60,000 is a loss of 10,000, so 14,40,000 is left with no interest in it."""
    def person(costs):
        return old2(tp2(1500000, date_of_birth=born, other_sources=dict(savings_interest=10000, deposit_interest=40000, other_expenses=costs)))
    r = person(60000)
    assert r["total_income"] == 1440000 and r["deductions_chapter_via"]["total_allowed"] == 0
    assert any("losses have used up" in w for w in r["warnings"]) and any("the portal's ITR-2 gives the deduction anyway" in w for w in r["warnings"])
    assert person(0)["deductions_chapter_via"][section] == limit


def test_a_house_loss_goes_against_salary_before_interest():
    r = old2(tp2(1500000, other_sources=dict(savings_interest=10000), house_properties=[dict(kind="self_occupied", loan_interest=200000)]))
    assert r["deductions_chapter_via"]["80TTA"] == 10000


# ---- half a rupee, for couples under the Portuguese Civil Code

@pytest.mark.parametrize("spouse", [dict(long_term_112A=500005, long_term_112=-300000), dict(long_term_112A=600001, long_term_112=-300000),
                                    dict(long_term_112A=300001, house_property=-60000)])
def test_an_odd_gain_shared_by_a_couple_comes_to_an_end(spouse):
    """The search for the best use of a loss once never ended on half a rupee. An odd rupee cannot change the tax by more than rounding."""
    odd = old2(tp2(300000, spouse_income_5a=spouse))
    even = old2(tp2(300000, spouse_income_5a=spouse | dict(long_term_112A=spouse["long_term_112A"] + 1)))
    assert abs(odd["net_tax"] - even["net_tax"]) <= 2
