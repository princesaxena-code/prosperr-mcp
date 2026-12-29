"""ITR-2 capital gains, scenarios 5 to 18 of docs/itr2_scenarios.md. Expected figures are worked out by hand from the Act."""
import pytest
from pydantic import ValidationError

from tests.helpers import new2, old2, tp2

SOLD = "2025-08-01"


def sale(kind="listed_equity", price=0, cost=0, bought="2020-01-01", sold=SOLD, **kw):
    return dict(kind=kind, sale_price=price, cost=cost, bought_on=bought, sold_on=sold, **kw)


def gains(*sales, gross=2075000, **kw):
    return new2(tp2(gross, sales=list(sales), **kw))


def by_rate(*sales, **kw):
    return gains(*sales, **kw)["capital_gains"]["by_rate"]


def warned(r, text):
    return any(text in w for w in r["warnings"])


# 5 and 6. Listed shares and equity funds (s.111A, 112A)

def test_short_and_long_term_shares():
    t = tp2(2075000, sales=[sale(price=300000, cost=200000, bought="2025-05-01"), sale(price=825000, cost=500000, bought="2023-01-10")])
    # New: tax on 20 lakh is 2,00,000; 20% of 1 lakh; 12.5% of the 2 lakh above 1.25 lakh.
    r = new2(t)
    assert (r["total_income"], r["tax_after_rebate"], r["net_tax"]) == (2425000, 200000 + 20000 + 25000, 254800)
    assert old2(t)["net_tax"] == 483600


def test_twelve_months_is_still_short_term():
    assert by_rate(sale(price=200, cost=100, bought="2024-08-01")) == {"short_term_111A": 100}
    assert by_rate(sale(price=200, cost=100, bought="2024-07-31")) == {"long_term_112A": 100}


@pytest.mark.parametrize("price, cost, value_2018, gain", [
    (500000, 100000, 300000, 200000),  # the value of 31 Jan 2018 is the cost
    (250000, 100000, 300000, 0),  # but not above the sale price
    (80000, 100000, 300000, -20000),  # and never below the real cost
    (500000, 400000, 300000, 100000)])
def test_shares_from_before_february_2018(price, cost, value_2018, gain):
    assert by_rate(sale(price=price, cost=cost, bought="2015-01-01", fair_value_2018=value_2018))["long_term_112A"] == gain


def test_loss_around_a_dividend_date_is_ignored():
    assert by_rate(sale(price=100000, cost=150000, bought="2025-07-01", loss_to_ignore=30000)) == {"short_term_111A": -20000}


def test_totals_from_a_broker_statement():
    r = by_rate(dict(kind="listed_equity", term="short", sale_price=300, cost=200), dict(kind="listed_equity", term="long", sale_price=900, cost=500))
    assert r == {"short_term_111A": 100, "long_term_112A": 400}


# 7. Other shares, bonds, funds, gold

@pytest.mark.parametrize("kind, bought, pool", [
    ("listed_security", "2024-07-31", "long_term_112"), ("listed_security", "2024-08-01", "short_term_slab"),
    ("unlisted_shares", "2023-07-31", "long_term_112"), ("unlisted_shares", "2023-08-01", "short_term_slab"),
    ("other_asset", "2023-07-31", "long_term_112"), ("other_asset", "2024-06-01", "short_term_slab"),
    ("debt_fund_or_unlisted_bond", "2023-04-01", "short_term_slab"),  # s.50AA, however long it was held
    ("depreciated_asset", "2010-04-01", "short_term_slab")])  # s.50
def test_term_and_rate_by_kind(kind, bought, pool):
    assert by_rate(sale(kind, 200000, 150000, bought)) == {pool: 50000}


def test_unlisted_shares_sold_below_fair_value():
    assert by_rate(sale("unlisted_shares", 100000, 50000, fair_value=180000)) == {"long_term_112": 130000}


# 8. Land and buildings (s.50C, 112(1)(a) second proviso)

@pytest.mark.parametrize("stamp, gain", [(1100000, 400000), (1100001, 500001), (900000, 400000)])
def test_stamp_value_counts_only_beyond_ten_percent(stamp, gain):
    assert by_rate(sale("land_or_building", 1000000, 600000, "2024-08-01", "2025-08-02", stamp_value=stamp))["short_term_slab"] == gain


def test_old_house_pays_no_more_than_20_percent_with_indexation():
    # Indexed cost 10,00,000 x 376/167 = 22,51,497. 20% of 7,48,503 is 1,49,701, against 12.5% of 20 lakh = 2,50,000.
    house = sale("land_or_building", 3000000, 1000000, "2010-06-01", residential_house=True)
    r = gains(house)
    assert r["capital_gains"]["tax_on_old_land_ignored"] == 250000 - 149701
    assert r["tax_after_rebate"] == 200000 + 149701
    # Not for a non-resident, nor for land bought from 23 Jul 2024.
    assert new2(tp2(2075000, sales=[house], residence="non_resident"))["tax_after_rebate"] == 450000


def test_indexation_does_not_make_a_loss():
    r = gains(sale("land_or_building", 1200000, 1000000, "2010-06-01"))
    assert (r["capital_gains"]["by_rate"], r["tax_at_special_rates"]["long_term_112"]["tax"]) == ({"long_term_112": 200000}, 0)


def test_improvements_and_expenses():
    r = gains(sale("land_or_building", 5000000, 1000000, "2010-06-01", transfer_expenses=100000,
                   improvements=[dict(spent_on="2015-06-01", amount=500000)]))
    line = r["capital_gains"]["sales"][0]
    # 22,51,497 + 5,00,000 x 376/254 = 7,40,157
    assert (line["gain"], line["indexed_cost"], line["indexed_gain"]) == (3400000, 2991654, 5000000 - 100000 - 2991654)


# 9. Gifts, inheritance and old assets (s.49(1), 55(2)(b))

def test_inherited_asset_keeps_the_earlier_date_and_cost():
    r = gains(sale("land_or_building", 3000000, 1000000, "2025-01-01", previous_owner_bought_on="2010-06-01"))
    assert r["tax_after_rebate"] == 200000 + 149701


def test_asset_from_before_2001_takes_its_value_on_that_date():
    r = gains(sale("land_or_building", 5000000, 50000, "1990-01-01", fair_value_2001=1000000))
    # Indexed: 37,60,000. 20% of 12,40,000 = 2,48,000, against 12.5% of 40 lakh = 5,00,000.
    assert (r["capital_gains"]["by_rate"]["long_term_112"], r["tax_at_special_rates"]["long_term_112"]["tax"]) == (4000000, 248000)


# 10 to 12. Exemptions (s.54, 54B, 54EC, 54F)

HOUSE = dict(kind="land_or_building", residential_house=True, sale_price=10000000, cost=4000000, bought_on="2024-08-01",
             previous_owner_bought_on="2015-08-01", sold_on=SOLD)  # gain 60 lakh


def exempt(x, base=HOUSE, **kw):
    r = gains({**base, "reinvestments": x if isinstance(x, list) else [x]}, **kw)
    return sum(r["capital_gains"]["sales"][0]["exemptions"].values()), r["warnings"]


def test_new_house():
    assert exempt(dict(section="54", spent=4500000, bought_on="2026-02-01"))[0] == 4500000
    assert exempt(dict(section="54", spent=2000000, deposited=1500000, bought_on="2026-02-01"))[0] == 3500000
    assert exempt(dict(section="54", spent=9000000, bought_on="2024-08-01"))[0] == 6000000  # a year before, and no more than the gain


@pytest.mark.parametrize("change, why", [
    (dict(bought_on="2024-07-31"), "within the time"), (dict(constructed=True, bought_on="2025-07-01"), "built before the sale"), (dict(section="54F"), "use section 54"),
    (dict(section="54B"), "farm land"), (dict(two_houses=True), None)])
def test_house_exemption_conditions(change, why):
    amount, warnings = exempt(dict(section="54", spent=4500000, bought_on="2026-02-01") | change)
    assert amount == (4500000 if why is None else 0)
    assert why is None or why in warnings[0]


def test_two_houses_only_up_to_two_crore():
    assert exempt(dict(section="54", spent=30000000, bought_on="2026-02-01", two_houses=True), HOUSE | dict(sale_price=24000001))[0] == 0
    assert exempt(dict(section="54", spent=30000000, bought_on="2026-02-01", two_houses=True), HOUSE | dict(sale_price=24000000))[0] == 20000000


def test_two_houses_only_under_section_54():
    plot = HOUSE | dict(residential_house=False)
    amount, warnings = exempt(dict(section="54F", spent=10000000, bought_on="2026-02-01", two_houses=True), plot)
    assert amount == 0 and "only section 54 allows two houses" in warnings[0]


def test_new_house_counts_up_to_ten_crore():
    big = HOUSE | dict(sale_price=204000000)  # gain 20 crore
    assert exempt(dict(section="54", spent=150000000, bought_on="2026-02-01"), big)[0] == 100000000
    # One limit, however the cost is entered (second proviso to s.54(1), and s.54(2)).
    assert exempt(dict(section="54", spent=80000000, deposited=80000000, bought_on="2026-02-01"), big)[0] == 100000000
    assert exempt([dict(section="54", spent=80000000, bought_on="2026-02-01"), dict(section="54", deposited=80000000)], big)[0] == 100000000


def test_house_from_the_sale_of_shares_is_in_proportion():
    shares = dict(kind="listed_equity", sale_price=5000000, transfer_expenses=0, cost=1000000, bought_on="2020-01-01", sold_on=SOLD)
    assert exempt(dict(section="54F", spent=2500000, bought_on="2026-02-01"), shares)[0] == 2000000  # half the price, half the gain
    assert exempt(dict(section="54F", spent=2500000, bought_on="2026-02-01", owned_more_than_one_house=True), shares)[0] == 0


def test_bonds_up_to_fifty_lakh_within_six_months():
    bonds = dict(section="54EC", spent=8000000, bought_on="2026-01-31")
    assert exempt(bonds)[0] == 5000000
    assert exempt(bonds | dict(bought_on="2026-02-02"))[0] == 0
    # One limit for all sales of the year.
    r = gains({**HOUSE, "reinvestments": [bonds]}, {**HOUSE, "reinvestments": [bonds]})
    assert r["capital_gains"]["by_rate"]["long_term_112"] == 12000000 - 5000000


def test_foreign_exchange_asset_only_for_a_non_resident_indian():
    shares = sale("unlisted_shares", 2000000, 1000000)
    new = dict(section="115F", spent=1000000, bought_on="2025-10-01")
    amount, warnings = exempt(new, shares)
    assert amount == 0 and "only for a non-resident Indian" in warnings[0]
    assert exempt(new, shares | dict(special_section="115E"), residence="non_resident")[0] == 500000  # half the price, half the gain


def test_farm_land():
    land = HOUSE | dict(residential_house=False, farm_land_used_two_years=True)
    assert exempt(dict(section="54B", spent=1000000, bought_on="2027-07-01"), land)[0] == 1000000


def test_exemption_taken_back():
    r = gains(withdrawn_exemptions=[dict(section="54", amount=700000, taxable_on="2025-10-01")])
    assert r["capital_gains"]["by_rate"] == {"long_term_112": 700000}


# 13. Buyback (s.2(22)(f), 46A)

def test_buyback_is_dividend_and_the_cost_is_a_loss():
    back = sale("listed_equity", 500000, 200000, bought_back=True)
    r = gains(back, sale(price=525000, cost=100000))
    assert r["other_sources"]["buyback_dividend"] == 500000 and r["gross_total_income"] == 2000000 + 500000 + 425000 - 200000
    assert r["losses_set_off_against"]["long_term_loss"] == {"long_term_112A": 200000}
    assert gains(back)["losses_carried_forward"]["long_term"] == 200000
    with pytest.raises(ValidationError, match="shares a company bought back"):
        tp2(0, sales=[sale("land_or_building", 500000, 200000, bought_back=True)])


# 16. Extra compensation; 17. Crypto (s.115BBH)

def test_extra_compensation_has_no_cost():
    assert by_rate(sale("land_or_building", 800000, enhanced_compensation=True)) == {"long_term_112": 800000}
    with pytest.raises(ValidationError):
        tp2(0, sales=[sale("land_or_building", 800000, 5, enhanced_compensation=True)])


def test_crypto():
    t = tp2(1575000, crypto_sales=[dict(sale_price=500000, cost=200000)])
    assert (new2(t)["tax_after_rebate"], old2(t)["net_tax"]) == (105000 + 90000, 374400)
    r = new2(tp2(1575000, crypto_sales=[dict(sale_price=500000, cost=200000), dict(sale_price=100000, cost=400000)]))
    assert r["tax_at_special_rates"]["crypto"]["tax"] == 90000 and warned(r, "crypto")
    with pytest.raises(ValidationError, match="sold_on"):
        tp2(0, crypto_sales=[dict(sale_price=500000, sold_on="2024-08-01")])


def test_crypto_does_not_use_the_unused_exemption_or_rebate():
    r = new2(tp2(0, salaries=[], crypto_sales=[dict(sale_price=100000)]))
    assert r["net_tax"] == 31200


def test_unused_exemption_reduces_gains():
    # 4,00,000 less 1,00,000 of slab income (after the standard deduction): 3 lakh of the 5 lakh gain is free, then 1.25 lakh.
    t = tp2(175000, sales=[sale(price=500000)])
    assert new2(t)["tax_at_special_rates"]["long_term_112A"] == {"income": 500000, "taxable": 200000, "tax": 9375}
    assert new2(t.model_copy(update={"residence": "non_resident"}))["tax_at_special_rates"]["long_term_112A"]["taxable"] == 500000


def test_no_rebate_on_gains():
    r = new2(tp2(1275000, sales=[sale(price=100000, bought="2025-05-01")]))
    assert (r["rebate_87A"], r["tax_after_rebate"]) == (0, 80000)  # total income 13 lakh
    r = new2(tp2(1175000, sales=[sale(price=100000, bought="2025-05-01")]))
    assert (r["total_income"], r["rebate_87A"], r["tax_after_rebate"]) == (1200000, 50000, 20000)  # at the limit: slab tax only
    r = old2(tp2(500000, sales=[sale(price=50000, bought="2025-05-01")]))
    assert (r["total_income"], r["rebate_87A"], r["tax_after_rebate"]) == (500000, 12500, 10000 + 10000 - 12500)  # s.111A is covered
    r = old2(tp2(500000, sales=[sale(price=50000)], deductions=dict(section_80c=0)))
    assert (r["rebate_87A"], r["tax_after_rebate"]) == (10000, 0)  # s.112A is not (and here it is under Rs 1.25 lakh)


# Surcharge with gains: earlier worked cases, checked against the utility

def test_marginal_relief_with_gains():
    t = tp2(4075000, sales=[sale(price=1625000, cost=500000, bought="2023-01-10")])
    r = new2(t)
    assert (r["total_income"], r["tax_after_rebate"], r["surcharge_before_relief"], r["marginal_relief"], r["net_tax"]) == (5125000, 905000, 90500, 3000, 1032200)
    assert (old2(t)["marginal_relief"], old2(t)["net_tax"]) == (9500, 1300000)


def test_gains_never_bear_more_than_15_percent():
    t = tp2(18075000, sales=[sale(price=10125000, cost=1000000, bought="2023-01-10")])
    assert (new2(t)["surcharge"], new2(t)["net_tax"]) == (915750, 7301580)
    assert (old2(t)["surcharge"], old2(t)["net_tax"]) == (951750, 7588620)
