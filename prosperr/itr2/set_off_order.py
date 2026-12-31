"""Trying the orders in which losses can be set off, and keeping the one with the lowest tax."""
from collections.abc import Iterator
from typing import NamedTuple

from ..common import RULES, round10
from .allowed import deductions
from .business_losses import BusinessLosses, used_in_the_head
from .heads import Heads
from .losses import SLAB_POOLS, Plan, Result, Turns, plans, set_off_losses
from .minimum_tax import MinimumTax, minimum_tax
from .models import Itr2Taxpayer
from .promoter import extra_tax
from .rates import has_rate, percent, special
from .tax import Income, Person, tax_lines


class Outcome(NamedTuple):
    """The year worked out with losses set off in one particular order."""
    losses: Result
    deductions: dict
    royalty: int  # part of the deductions that minimum tax adds back: royalties, and in ITR-3 those of units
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
             if amount and pool not in heads.winnings() and (pool in heads.treaty_rates or has_rate(pool))]
    extra = extra_tax({pool: sum(p) for pool, p in heads.promoter.items()}, pools)
    return (*gains, *extra, *(line._replace(amount=pools.get(line.name, line.amount)) for line, _ in heads.flat if pools.get(line.name, line.amount)))


def _sources_to_keep(t: Itr2Taxpayer, heads: Heads, regime: str) -> int:
    """Dividend has a limited surcharge, and 80TTA and 80TTB need interest that losses have not used up."""
    interest = min(t.other_sources.savings_interest + t.other_sources.deposit_interest, RULES["deductions"]["80ttb_cap"]) if regime == "old" else 0
    return min(max(0, heads.sources), heads.dividend + interest)


def outcome(t: Itr2Taxpayer, heads: Heads, regime: str, person: Person, plan: Plan, turns: Turns = "usual") -> Outcome:
    warnings: list = []
    late = t.filing_date > heads.due_date and not t.late_loss_allowed
    business = heads.business and BusinessLosses(heads.business, heads.salary_income, t.specified_losses_brought_forward, t.depreciation_brought_forward)
    losses = set_off_losses(heads.house, (0 if business else heads.salary_income) + max(0, heads.sources), max(0, -heads.sources), heads.race_horses,
                            heads.gains, t.losses_brought_forward, regime, plan, warnings, late, turns,
                            {name: line.amount for name, line in heads.winnings().items()}, _sources_to_keep(t, heads, regime), business, heads.due_date)
    at_slab_rates = sum(losses.pools.get(pool, 0) for pool in SLAB_POOLS)
    lines = _special_lines(heads, losses.pools, regime)
    gti = at_slab_rates + sum(s.amount for s in lines)
    allowed, royalty = deductions(t, heads, regime, person.age, at_slab_rates, warnings, losses.pools)
    dividend = min(heads.dividend, losses.pools["other_heads"], at_slab_rates - allowed["total_allowed"])
    income = Income(round10(gti - allowed["total_allowed"]), dividend, t.agricultural_income, lines, heads.tax_to_ignore)
    return Outcome(losses, allowed, royalty, gti, income, tax_lines(income, regime, person),
                   minimum_tax(income.total, royalty, regime, at_lower_rate=getattr(t, "ifsc_unit_income", 0)), warnings)


def _untaxed_slab_income(agricultural: int, regime: str, person: Person) -> int:
    """The most slab income on which the rebate leaves no tax. Agricultural income makes it less than the rebate's limit."""
    low, high = 0, RULES[regime]["rebate_income_limit"]
    while low < high:
        middle = (low + high + 1) // 2
        taxed = tax_lines(Income(middle, agricultural=agricultural), regime, person)["tax_after_rebate"]
        low, high = (low, middle - 1) if taxed else (middle, high)
    return low


def _shares_of_112a(t: Itr2Taxpayer, heads: Heads, regime: str, person: Person, rates: dict, above_free: int, turns: Turns) -> Iterator[int]:
    """How much loss to use on the gain u/s 112A in the old regime, up to `above_free`, which can end in half a rupee (s.5A). The rebate covers the tax on all other income
    (s.112A(6)), so the other losses need only bring that tax down to the rebate's limit."""
    others = [(pool, None) for pool in sorted(rates, key=lambda p: -rates[p]) if pool != "long_term_112A"]
    for i in range(len(others) + 1):
        most = int(above_free)  # whole rupees, or the search would never close in on half a rupee
        low, high = 0, most
        while low < high:
            middle = (low + high + 1) // 2
            plan = [("long_term_112A", middle), *others[:i], ("slab", None), *others[i:], ("long_term_112A", None)]
            used_up = outcome(t, heads, regime, person, plan, turns).lines["rebate_87A"] >= RULES[regime]["rebate_max"]
            low, high = (low, middle - 1) if used_up else (middle, high)
        yield above_free if low == most else low


def cheapest(t: Itr2Taxpayer, heads: Heads, regime: str, person: Person) -> Outcome:
    """Tries the orders of loss set-off and keeps the lowest tax; between equals, the one that leaves more loss for later years."""
    rates = {pool: heads.treaty_rates[pool] if pool in heads.treaty_rates else percent(pool) for pool, amount in heads.gains.items()
             if amount > 0 and pool not in SLAB_POOLS} | {name: line.rate for name, line in heads.winnings().items()}
    first = outcome(t, heads, regime, person, [*((pool, None) for pool in rates), ("slab", None)])
    if not any(first.losses.set_off.values()):
        return first
    # What brings slab income down to each slab limit, starting from its size after deductions and earlier losses of the same
    # head, but before any other loss.
    slab = heads.salary_income + sum(max(0, x) for x in (heads.house, heads.sources, heads.race_horses, heads.gains.get("short_term_slab", 0)))
    slab -= first.losses.set_off["earlier_house_property_loss"] + first.losses.set_off["earlier_race_horses_loss"]
    if heads.business:
        slab += heads.business.income - used_in_the_head(first.losses.against)
    slab -= deductions(t, heads, regime, person.age, slab, [])[0]["total_allowed"]
    limits = {upper for upper, _ in person.slabs(regime) if upper} | {RULES[regime]["rebate_income_limit"]}
    limits.add(_untaxed_slab_income(t.agricultural_income, regime, person))
    limits |= {limit - t.agricultural_income for limit in limits if limit > t.agricultural_income}  # it uses up the lower slabs
    just_above = RULES[regime]["rebate_income_limit"] + 10
    # With farm income the tax can be lower just above the limit, as s.87A caps the rebate only up to it.
    farm_case = t.agricultural_income > RULES["agricultural_income_limit"] and RULES[regime]["rebate_marginal_relief"] and slab > just_above
    limits |= {just_above} if farm_case else set()
    # Marginal relief just above a surcharge limit compares with the tax at that limit, where slab income is less by the excess (see _at_floor).
    excess = [first.income.total - floor for floor, _ in RULES[regime]["surcharge"] if floor < first.income.total < floor * 1.1]
    limits |= {limit + x for limit in limits for x in excess}
    steps = {slab - limit for limit in limits if slab > limit}
    # The surcharge rates above 15% look only at income other than dividends and gains. The 10 is for rounding total income.
    other = slab - first.income.dividend + sum(line.amount for line in first.income.special if not line.capped)
    steps |= {other - floor + 10 for floor, rate in RULES[regime]["surcharge"]
              if rate > RULES["surcharge_limit_on_dividends_and_gains"] and other > floor}
    above_free = max(0, heads.gains.get("long_term_112A", 0) - RULES["special_rates"]["long_term_112A"]["free"])
    tax_free = [above_free] if above_free else []
    outcomes = [outcome(t, heads, regime, person, plan) for plan in plans(rates, sorted(steps), tax_free)]
    if above_free and regime == "old" and first.income.total <= RULES[regime]["rebate_income_limit"]:
        for turns in ("usual", "house_off_112a"):
            shares = sorted(set(_shares_of_112a(t, heads, regime, person, rates, above_free, turns)) - {0})
            outcomes += [outcome(t, heads, regime, person, plan, turns) for plan in plans(rates, [], shares)]
    if farm_case:  # only here can it pay to leave a long-term loss unused, by giving its place to a short-term loss
        outcomes += [outcome(t, heads, regime, person, plan, "short_term_first") for plan in plans(rates, [slab - just_above], tax_free)]
    return min(outcomes, key=lambda x: (x.tax, -sum(x.losses.carried_forward.values()) - sum(
        sum(years.values()) for years in x.losses.by_year.values())))
