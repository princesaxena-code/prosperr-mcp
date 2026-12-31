"""Capital gains of the year, gathered by the rate that applies."""
from fractions import Fraction
from typing import NamedTuple

from ..common import RULES
from .periods import NONE, Periods, add, in_period
from .promoter import percent_for
from .rates import has_rate, percent
from .sale_models import CryptoSale, Sale, WithdrawnExemption
from .sales import gain_on
from .treaties import treaty_rate


class Gains(NamedTuple):
    pools: dict[str, int]  # net gain by rate; negative for a loss
    periods: dict[str, Periods]  # the same, by when it arose
    treaty_rates: dict[str, Fraction]  # for the pools that a tax treaty covers
    tax_to_ignore: int  # s.112(1)(a) second proviso
    crypto: Periods
    buyback_dividend: Periods
    lines: list[dict]
    promoter: dict[str, Periods]  # gains of a promoter on a buy-back, by rate: see promoter.py


def capital_gains(sales: list[Sale], withdrawn: list[WithdrawnExemption], crypto: list[CryptoSale], resident: bool,
                  warnings: list) -> Gains:
    periods: dict[str, Periods] = {}
    treaty_rates: dict[str, Fraction] = {}
    promoter: dict[str, Periods] = {}
    lines, ignore, bonds_left, buyback = [], 0, RULES["capital_gains"]["bonds_54ec_cap"], NONE

    def put(pool: str, amounts: Periods) -> None:
        periods[pool] = add(periods.get(pool, NONE), amounts)
    for s in sales:
        g = gain_on(s, resident, bonds_left, warnings)
        bonds_left -= g.bonds
        ignore += g.tax_to_ignore
        pool, act_rate = g.pool, percent(g.pool) if has_rate(g.pool) else Fraction(30)
        extra = percent_for(g.pool) if s.promoter and s.bought_back else Fraction(0)
        rate = treaty_rate(s.treaty, act_rate + extra, resident, warnings)
        if rate is not None and g.amount > 0:
            pool = f"{g.pool}_treaty_{float(rate):g}"
            treaty_rates[pool] = rate
        put(pool, g.periods)
        lines.append(g.lines)
        if extra and rate is None and g.amount > 0:  # a treaty's rate is for all the income-tax on the gain, the extra tax included
            promoter[pool] = add(promoter.get(pool, NONE), g.periods)
        if s.bought_back and RULES["buyback"] == "dividend":  # s.2(22)(f)
            buyback = add(buyback, in_period(s.sale_price, s.sold_on))
    for w in withdrawn:
        put("long_term_112" if w.term == "long" else "short_term_slab", in_period(w.amount, w.taxable_on))
        lines.append({"kind": f"exemption_withdrawn_{w.section}", "term": w.term, "taxable_gain": w.amount})
    # s.115BBH(2): only the purchase price is deducted, and a loss reduces nothing.
    crypto_gains = add(*(in_period(max(0, c.sale_price - c.cost), c.sold_on) for c in crypto))
    if any(c.cost > c.sale_price for c in crypto):
        warnings.append("Loss on a crypto sale is ignored: it cannot be set off or carried forward (s.115BBH)")
    return Gains({name: sum(p) for name, p in periods.items()}, periods, treaty_rates, ignore, crypto_gains, buyback, lines, promoter)
