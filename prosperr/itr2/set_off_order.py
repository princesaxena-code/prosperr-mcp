"""Trying the orders in which losses can be set off, and keeping the one with the lowest tax."""
from typing import NamedTuple

from ..common import RULES, round10, to_date
from .allowed import deductions
from .heads import Heads
from .losses import SLAB_POOLS, Plan, Result, plans, set_off_losses
from .minimum_tax import MinimumTax, minimum_tax
from .models import Itr2Taxpayer
from .rates import RATES, percent, special
from .tax import Income, Person, tax_lines


class Outcome(NamedTuple):
    """The year worked out with losses set off in one particular order."""
    losses: Result
    deductions: dict
    royalty: int  # part of the deductions that minimum tax adds back
    gross_total_income: int
    income: Income
    lines: dict
    minimum: MinimumTax
    warnings: list

    @property
    def tax(self) -> int:
        return max(self.lines["tax_with_cess"], self.minimum.tax)


def _special_lines(heads: Heads, pools: dict[str, int], regime: str) -> tuple:
    gains = [special(pool, amount, regime, heads.treaty_rates.get(pool)) for pool, amount in pools.items()
             if amount and (pool in heads.treaty_rates or pool in RATES)]
    return (*gains, *(line for line, _ in heads.flat))


def outcome(t: Itr2Taxpayer, heads: Heads, regime: str, person: Person, plan: Plan) -> Outcome:
    warnings: list = []
    late = t.filing_date > to_date(RULES["due_date"]) and not t.late_loss_allowed
    losses = set_off_losses(heads.house, heads.salary_income + max(0, heads.sources), max(0, -heads.sources), heads.race_horses,
                            heads.gains, t.losses_brought_forward, regime, plan, warnings, late)
    at_slab_rates = sum(losses.pools.get(pool, 0) for pool in SLAB_POOLS)
    lines = _special_lines(heads, losses.pools, regime)
    gti = at_slab_rates + sum(s.amount for s in lines)
    allowed, royalty = deductions(t, regime, person.age, at_slab_rates, warnings)
    dividend = min(heads.dividend, losses.pools["other_heads"], at_slab_rates - allowed["total_allowed"])
    income = Income(round10(gti - allowed["total_allowed"]), dividend, t.agricultural_income, lines, heads.tax_to_ignore)
    return Outcome(losses, allowed, royalty, gti, income, tax_lines(income, regime, person),
                   minimum_tax(income.total, royalty, regime), warnings)


def _untaxed_slab_income(agricultural: int, regime: str, person: Person) -> int:
    """The most slab income on which the rebate leaves no tax. Agricultural income makes it less than the rebate's limit."""
    low, high = 0, RULES[regime]["rebate_income_limit"]
    while low < high:
        middle = (low + high + 1) // 2
        taxed = tax_lines(Income(middle, agricultural=agricultural), regime, person)["tax_after_rebate"]
        low, high = (low, middle - 1) if taxed else (middle, high)
    return low


def cheapest(t: Itr2Taxpayer, heads: Heads, regime: str, person: Person) -> Outcome:
    """Tries the orders of loss set-off and keeps the lowest tax; between equals, the one that leaves more loss for later years."""
    rates = {pool: heads.treaty_rates[pool] if pool in heads.treaty_rates else percent(pool) for pool, amount in heads.gains.items()
             if amount > 0 and pool not in SLAB_POOLS}
    first = outcome(t, heads, regime, person, [*((pool, None) for pool in rates), ("slab", None)])
    if not any(first.losses.set_off.values()):
        return first
    # What brings slab income down to each slab limit, starting from its size after deductions and earlier losses of the same
    # head, but before any other loss.
    slab = heads.salary_income + sum(max(0, x) for x in (heads.house, heads.sources, heads.race_horses, heads.gains.get("short_term_slab", 0)))
    slab -= first.losses.set_off["earlier_house_property_loss"] + first.losses.set_off["earlier_race_horses_loss"]
    slab -= deductions(t, regime, person.age, slab, [])[0]["total_allowed"]
    limits = {upper for upper, _ in person.slabs(regime) if upper} | {RULES[regime]["rebate_income_limit"]}
    limits.add(_untaxed_slab_income(t.agricultural_income, regime, person))
    limits |= {limit - t.agricultural_income for limit in limits if limit > t.agricultural_income}  # it uses up the lower slabs
    steps = {slab - limit for limit in limits if slab > limit}
    # The surcharge rates above 15% look only at income other than dividends and gains. The 10 is for rounding total income.
    other = slab - first.income.dividend + sum(line.amount for line in first.income.special if not line.capped)
    steps |= {other - floor + 10 for floor, rate in RULES[regime]["surcharge"]
              if rate > RULES["surcharge_limit_on_dividends_and_gains"] and other > floor}
    above_free = max(0, heads.gains.get("long_term_112A", 0) - RATES["long_term_112A"]["free"])
    outcomes = [outcome(t, heads, regime, person, plan) for plan in plans(rates, sorted(steps), above_free)]
    return min(outcomes, key=lambda x: (x.tax, -sum(x.losses.carried_forward.values()) - sum(
        sum(years.values()) for years in x.losses.by_year.values())))
