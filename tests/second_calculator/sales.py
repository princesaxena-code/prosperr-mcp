"""Random sales, each with its gain worked out a second time from s.2(42A), 48 to 55A and 54 to 54F."""
from datetime import date, timedelta
from fractions import Fraction as F

from prosperr.common import RULES

from .itr1 import rupee

INDEX = RULES["capital_gains"]["cost_inflation_index"]  # the notified table itself, not a calculation
MONTHS = {"listed_equity": 12, "listed_security": 12, "land_or_building": 24, "unlisted_shares": 24, "other_asset": 24}
START_2001, NEW_RATES = date(2001, 4, 1), date(2024, 7, 23)
EDGES = [START_2001 - timedelta(days=1), START_2001, date(2018, 1, 31), date(2018, 2, 1), NEW_RATES - timedelta(days=1), NEW_RATES]


def months_on(d: date, months: int) -> date:
    year, month = divmod(d.year * 12 + d.month - 1 + months, 12)
    last = (date(year + (month + 1) // 12, (month + 1) % 12 + 1, 1) - timedelta(days=1)).day
    return date(year, month + 1, min(d.day, last))


def _index(d: date) -> int:
    return INDEX[str(max(2001, d.year - (d.month < 4)))]


def _reinvestment(rng, section: str, sold: date) -> dict:
    limits = [months_on(sold, m) + timedelta(days=x) for m in (-12, 0, 6, 24, 36) for x in (-1, 0, 1)]
    return dict(section=section, spent=rng.randrange(8000000), bought_on=rng.choice([sold + timedelta(days=rng.randrange(-500, 1200)), rng.choice(limits)]),
                constructed=section in ("54", "54F") and rng.random() < 0.3, owned_more_than_one_house=section == "54F" and rng.random() < 0.1)


def _allowed(x: dict, s: dict, long_term: bool) -> bool:
    land, sold, on = s["kind"] == "land_or_building", s["sold_on"], x["bought_on"]
    if x["section"] == "54EC":
        return long_term and land and sold <= on <= months_on(sold, 6)
    if x["section"] == "54B":
        return s["farm_land_used_two_years"] and sold <= on <= months_on(sold, 24)
    in_time = on <= months_on(sold, 36) if x["constructed"] else months_on(sold, -12) <= on <= months_on(sold, 24)
    if x["section"] == "54":
        return long_term and s["residential_house"] and in_time
    return long_term and not s["residential_house"] and not x["owned_more_than_one_house"] and in_time


def random_sale(rng) -> tuple[dict, str, int, int]:
    """(sale, rate it falls under, taxable gain, tax on old land to be ignored)"""
    kind, sold, price = rng.choice(list(MONTHS)), date(2025, 4, 1) + timedelta(days=rng.randrange(365)), rng.randrange(1, 9000000)
    limit = months_on(sold, -MONTHS[kind])
    got = rng.choice([sold - timedelta(days=rng.randrange(1, 12000)), limit + timedelta(days=rng.randrange(-1, 2)), rng.choice(EDGES)])
    s = dict(kind=kind, sold_on=sold, sale_price=price, cost=rng.randrange(6000000) // rng.choice([1, 3, 10]), transfer_expenses=rng.choice([0, rng.randrange(90000)]),
             bought_on=got, residential_house=False, farm_land_used_two_years=False)
    if rng.random() < 0.3:
        s |= dict(previous_owner_bought_on=got, bought_on=min(sold, got + timedelta(days=rng.randrange(4000))))
    long_term, value, cost, improvements = sold > months_on(got, MONTHS[kind]), price, s["cost"], []
    if kind == "land_or_building":
        use = rng.choice(["residential_house", "farm_land_used_two_years", None])
        s |= {use: True} if use else {}
        s["stamp_value"] = rng.choice([0, price * 110 // 100, price * 110 // 100 + 1, rng.randrange(12000000)])
        value = s["stamp_value"] if s["stamp_value"] > F(price * 11, 10) else price
    if kind == "unlisted_shares":
        s["fair_value"] = rng.choice([0, rng.randrange(9000000)])
        value = max(price, s["fair_value"])
    if got < START_2001:
        s["fair_value_2001"] = rng.randrange(4000000)
        cost = max(cost, s["fair_value_2001"])
    if kind == "listed_equity" and rng.random() < 0.5:
        s["fair_value_2018"] = rng.randrange(9000000)
        cost = max(cost, min(s["fair_value_2018"], value)) if long_term and got < date(2018, 2, 1) else cost
    elif kind != "listed_equity" and sold > max(got, START_2001) and rng.random() < 0.3:
        first = max(got, START_2001)
        improvements = [(first + timedelta(days=rng.randrange((sold - first).days + 1)), rng.randrange(500000)) for _ in range(rng.randrange(1, 3))]
        s["improvements"] = [dict(spent_on=on, amount=amount) for on, amount in improvements]
    net = value - s["transfer_expenses"]
    gain, exempt = net - cost - sum(amount for _, amount in improvements), 0
    s["reinvestments"] = [_reinvestment(rng, section, sold) for section in rng.sample(["54", "54B", "54EC", "54F"], rng.choice([0, 0, 1, 2]))]
    for x in s["reinvestments"]:
        if gain > 0 and _allowed(x, s, long_term):
            money = min(x["spent"], 5000000) if x["section"] == "54EC" else x["spent"]
            share = min(gain, rupee(F(gain * money, net))) if x["section"] == "54F" else money
            exempt += min(share, gain - exempt)
    ignored = 0
    if long_term and kind == "land_or_building" and got < NEW_RATES:
        indexed = rupee(F(cost * _index(sold), _index(got))) + sum(rupee(F(amount * _index(sold), _index(on))) for on, amount in improvements)
        ignored = max(0, rupee(F(max(0, gain - exempt), 8)) - rupee(F(max(0, net - indexed - exempt), 5)))
    pools = {"listed_equity": ("short_term_111A", "long_term_112A")}.get(kind, ("short_term_slab", "long_term_112"))
    return s, pools[long_term], gain - exempt, ignored
