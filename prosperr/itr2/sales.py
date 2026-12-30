"""Gain or loss on one sale."""
from datetime import date
from fractions import Fraction
from typing import NamedTuple

from ..common import RULES, nearest, to_date
from .exemptions import add_months, exemption
from .periods import Periods, in_period
from .sale_models import SHARES, Sale

START_2001 = date(2001, 4, 1)


class Gain(NamedTuple):
    pool: str  # which rate applies: see pools.py
    amount: int  # after exemptions; negative for a loss
    periods: Periods
    tax_to_ignore: int  # land and buildings bought before 23 Jul 2024: tax above the old 20% with indexation
    bonds: int  # put into 54EC bonds
    lines: dict


def _index(d: date) -> int:
    year = d.year if d.month > 3 else d.year - 1
    return RULES["capital_gains"]["cost_inflation_index"][str(max(2001, year))]


def _transferred_on(s: Sale) -> date:
    """Turning an asset into stock is the transfer, though the gain is taxed when the stock is sold (s.2(47)(iv), 45(2))."""
    return s.became_stock_on or s.sold_on


def is_long_term(s: Sale) -> bool:
    """s.2(42A), 50, 50AA and 50B."""
    if s.kind in ("debt_fund_or_unlisted_bond", "depreciated_asset"):
        return False
    if s.term:
        return s.term == "long"
    held_from = s.previous_owner_bought_on or s.bought_on
    return _transferred_on(s) > add_months(held_from, RULES["capital_gains"]["months_for_long_term"][s.kind])


def _taxed_as_dividend(s: Sale) -> bool:
    """A buy-back before April 2026: the price is dividend and the cost a capital loss. Later ones are ordinary capital gains (s.69 of the new Act)."""
    return s.bought_back and RULES["buyback"] == "dividend"


def _price(s: Sale) -> int:
    """Full value of consideration, with the values the Act puts in its place."""
    if _taxed_as_dividend(s):
        return 0  # s.46A proviso
    if s.kind == "land_or_building" and s.stamp_value * 100 > s.sale_price * RULES["capital_gains"]["stamp_value_tolerance_percent"]:
        return s.stamp_value  # s.50C
    return max(s.sale_price, s.fair_value)  # s.50CA


def _cost(s: Sale, price: int, long_term: bool) -> int:
    got = s.previous_owner_bought_on or s.bought_on
    cost = max(0, s.cost - s.exempt_gain_taken_off_cost)
    if got and got < START_2001:
        cost = max(cost, s.fair_value_2001)  # s.55(2)(b)
    if long_term and s.fair_value_2018 and (got is None or got < to_date(RULES["capital_gains"]["fair_value_2018_if_acquired_before"])):
        cost = max(cost, min(s.fair_value_2018, price))  # s.55(2)(ac)
    return cost


def _uses_foreign_currency(s: Sale, resident: bool, long_term: bool) -> bool:
    """s.48 first proviso: a non-resident's shares and debentures of Indian companies. Not s.50AA; nor long-term gains under s.112A
    (s.48 third proviso) or, on unlisted shares, s.112(1)(c)(iii); nor s.115AC(3), 115ACA(3) and 115AD(3). s.115D(2) leaves it for 115E."""
    if resident or s.kind not in SHARES or s.special_section not in (None, "115E"):
        return False
    return not long_term or s.kind == "listed_security" or s.kind == "unlisted_shares" and s.special_section == "115E"


def _in_foreign_currency(s: Sale, price: int, cost: int) -> int:
    """s.48 first proviso and Rule 115A."""
    f = s.foreign_currency
    gain = (Fraction(price - s.transfer_expenses) / Fraction(str(f.average_rate_at_sale))
            - Fraction(cost) / Fraction(str(f.average_rate_at_purchase))) * Fraction(str(f.buying_rate_at_sale))
    return round(gain)


def _pool(s: Sale, long_term: bool) -> str:
    if _taxed_as_dividend(s):  # always a loss, kept apart so that it can go against any gain
        return "long_term_buyback" if long_term else "short_term_buyback"
    if long_term and s.special_section in ("115AC", "115ACA", "115E"):
        return f"long_term_{s.special_section}"
    if s.kind == "listed_equity":
        return "long_term_112A" if long_term else "short_term_111A"
    if s.special_section == "115AD" and not long_term:
        return "short_term_115AD"
    return "long_term_112" if long_term else "short_term_slab"


def gain_on(s: Sale, resident: bool, bonds_left: int, warnings: list) -> Gain:
    long_term = is_long_term(s)
    price = _price(s)
    cost, improvements = _cost(s, price, long_term), sum(i.amount for i in s.improvements)
    gain = price - s.transfer_expenses - cost - improvements
    if s.foreign_currency and _uses_foreign_currency(s, resident, long_term):
        gain = _in_foreign_currency(s, price, cost)
    elif s.foreign_currency:
        warnings.append(f"Exchange rates not used for a sale of {s.kind}: s.48 first proviso does not cover it, so the gain is in rupees")
    if s.became_stock_on and s.became_stock_on < to_date(RULES["capital_gains"]["old_land_acquired_before"]):
        warnings.append("An asset turned into stock before 23 July 2024 was transferred on that day, when other rates applied (such as 20% with indexation). "
                        "This year's rates were used, as the return has no place for the old ones: check with a tax professional")
    if gain < 0:
        gain = min(0, gain + s.loss_to_ignore)  # s.94(7), (8)
    exempt, bonds = exemption(s, gain, price - s.transfer_expenses, long_term, bonds_left, warnings) if gain > 0 else ({}, 0)
    taxable = gain - sum(exempt.values())

    ignore, lines = 0, {}
    got = s.previous_owner_bought_on or s.bought_on
    if (resident and long_term and s.kind == "land_or_building" and got < to_date(RULES["capital_gains"]["old_land_acquired_before"])):
        now = _index(_transferred_on(s))
        indexed_cost = nearest(Fraction(cost * now, _index(got)))
        indexed_improvements = sum(nearest(Fraction(i.amount * now, _index(i.spent_on))) for i in s.improvements)
        indexed = max(0, price - s.transfer_expenses - indexed_cost - indexed_improvements - sum(exempt.values()))
        # Whole rupees, as the return has them (Schedule CG, B1ei).
        new_tax = nearest(max(0, taxable) * Fraction(str(RULES["capital_gains"]["long_term_percent"])) / 100)
        ignore = max(0, new_tax - nearest(Fraction(indexed * RULES["capital_gains"]["old_land_percent"], 100)))
        lines = {"indexed_cost": indexed_cost + indexed_improvements, "indexed_gain": indexed, "tax_ignored": ignore}
    lines = {"kind": s.kind, "term": "long" if long_term else "short", "sale_value": price, "cost": cost + improvements,
             **lines, "gain": gain, "exemptions": exempt, "taxable_gain": taxable}
    return Gain(_pool(s, long_term), taxable, in_period(taxable, s.sold_on), ignore, bonds, lines)
