"""All business income of the year: each business from its books, presumptive income, and what comes from firms and associations."""
from collections.abc import Callable
from datetime import date
from fractions import Fraction
from typing import NamedTuple

from ..basis import rupees
from ..common import RULES
from .adjustments import added_income, also_allowed, not_allowed, special_accounts, taxed_elsewhere, unpaid
from .depreciation import block_result, power_result
from .models import Business
from .presumptive import presumptive_income


class Filing(NamedTuple):
    """What the need for an audit decides."""
    due: date
    audited: bool


class Profit(NamedTuple):
    """One business. `net` and `depreciation` are the taxable part, after any farm share."""
    net: int  # before depreciation
    depreciation: int
    farm: int
    gains: list[tuple[int, date | None]]  # s.50
    capital_35ad: int
    depreciation_without_35ad: int
    lines: dict


class BusinessIncome(NamedTuple):
    ordinary: int  # negative for a loss, which has no depreciation in it
    protected: int  # presumptive income of 2026-27, against which no loss can be set
    speculation: int
    specified: int
    depreciation_left: int  # of this year, for want of profit (s.32(2))
    no_earlier_losses: bool  # s.44BB(4) and 44BBD(3); s.61(4) of the new Act protects only that income
    farm: int
    gains: list[tuple[int, date | None]]
    added_for_minimum_tax: int  # s.115JC(2)(iii)
    association_share: int  # taxed already in the association's hands, at ordinary rates
    due_in_march: int  # income u/s 44AD and 44ADA: see presumptive.py
    taxable_profits: dict[int, int]  # of each business, by its place
    lines: dict

    @property
    def income(self) -> int:
        return max(0, self.ordinary) + self.protected + max(0, self.speculation) + max(0, self.specified)

    def with_spouse(self, spouse, half: Callable) -> "BusinessIncome":
        """s.5A: half of what both spouses earned."""
        return self._replace(
            ordinary=half(self.ordinary + spouse.business), speculation=half(self.speculation + spouse.speculation), specified=half(self.specified + spouse.specified),
            protected=half(self.protected), depreciation_left=half(self.depreciation_left), added_for_minimum_tax=half(self.added_for_minimum_tax),
            association_share=half(self.association_share), farm=half(self.farm), due_in_march=half(self.due_in_march))


def business_profit(b: Business, regime: str, due: date, resident: bool, warnings: list) -> Profit:
    blocks = [block_result(x, regime) for x in b.asset_blocks]
    power = [power_result(x, warnings) for x in b.power_assets]
    capital = sum(x.capital_35ad for x in blocks)
    balancing = sum(x.income for x in power)
    minus, back = taxed_elsewhere(b.taxed_elsewhere), not_allowed(b.not_allowed) | unpaid(b.unpaid_dues, b.employees_fund_shares, due)
    more, less = added_income(b.added_income), also_allowed(b.also_allowed, regime, resident, warnings)
    before = (b.net_profit - minus + b.depreciation_in_books + sum(back.values()) + sum(more.values()) + balancing
              - sum(less.values()) - b.own_farm_produce_used - capital)
    depreciation = sum(x.depreciation for x in (*blocks, *power))
    deposit = special_accounts(b.also_allowed, before - depreciation, regime, warnings)
    before -= deposit
    profit, share = before - depreciation, Fraction(1)
    if b.crop:
        share = Fraction(RULES["business"]["farm_share_taxed_percent"][b.crop], 100)
    farm = max(0, profit - rupees(profit * share))
    if b.crop and profit < 0:
        warnings.append(f"{b.name}: only the business part of the loss counts here. The farm part can be set against farm income of the next eight years, which is not worked out")
    lines = {
        "name": b.name, "kind": b.kind, "profit_in_books": b.net_profit, "taxed_elsewhere_or_exempt": -minus, "depreciation_in_books": b.depreciation_in_books,
        "not_allowed": back, "added_income": more | ({"power_assets_sold_41_2": balancing} if balancing else {}), "also_allowed": less, "own_farm_produce_used": b.own_farm_produce_used,
        "special_accounts_33AB_33ABA": deposit, "capital_35AD": capital, "depreciation": depreciation, "additional_depreciation": sum(x.additional for x in blocks),
        "closing_values": [x.closing_value for x in blocks], "farm_income": farm, "profit": rupees(profit * share)}
    return Profit(rupees(before * share), rupees(depreciation * share), farm, [(x.gain, x.sold_on) for x in blocks if x.gain], capital,
                  sum(x.depreciation_without_35ad for x in blocks), lines)


def _net(profits: list[Profit], extra=0) -> tuple[int, int]:
    """(income or loss, depreciation that found no profit). Depreciation comes last, so that a loss never has any in it (s.32(2), 72(2))."""
    before, depreciation = extra + sum(p.net for p in profits), sum(p.depreciation for p in profits)
    used = min(depreciation, max(0, before))
    return before - used, depreciation - used


def _head_office(t, income_before, warnings: list) -> int:
    """s.44C: what is not allowed of a non-resident's head office expenses, above 5% of adjusted total income."""
    spent = sum(b.head_office_expenses for b in t.businesses)
    if not spent:
        return 0
    if t.is_resident:
        warnings.append("head_office_expenses are limited only for a non-resident (s.44C): nothing was added back")
        return 0
    adjusted = income_before + spent
    if adjusted < 0:
        if t.average_adjusted_income is None:
            warnings.append("Head office expenses: income before them is a loss, so the limit is 5% of the average of the last three years (s.44C). Give average_adjusted_income. Nothing was allowed until then")
        adjusted = t.average_adjusted_income or 0
    return max(0, spent - rupees(Fraction(max(0, adjusted) * RULES["business"]["head_office_percent"]) / 100))


def business_income(t, regime: str, due: date, income_of_other_heads, warnings: list) -> BusinessIncome:
    """`income_of_other_heads` is only for the limit of s.44C."""
    profits = [business_profit(b, regime, due, t.is_resident, warnings) for b in t.businesses]
    presumed = presumptive_income(t.presumptive, t.status, warnings, t.non_resident_businesses)
    firms = sum(f.interest + f.pay - f.not_allowed_to_firm - f.expenses for f in t.firms)
    counted = [a for a in t.association_shares if a.association_taxed_at != "highest_rate"]
    associations = sum(max(0, a.share) for a in counted)
    if any(a.share < 0 for a in counted):
        warnings.append("The loss of an association stays with it, to be carried forward in its own return. The member's share of the loss was left out")
    closed = sum(max(0, c.received - c.loss_of_last_year) for c in t.closed_businesses)  # s.41(5)
    can_lose = RULES["presumptive"]["losses_can_be_set_off"]
    extra = firms + associations + closed + (presumed.total if can_lose else 0)

    def of(*kinds: str) -> list[Profit]:
        return [p for p, b in zip(profits, t.businesses) if b.kind in kinds]
    everything = income_of_other_heads + extra + sum(p.net - p.depreciation for p in profits) + (0 if can_lose else presumed.total)
    office = _head_office(t, everything, warnings)
    ordinary, left = _net(of("business", "profession"), extra + office)
    speculation, left_2 = _net(of("speculation"))
    specified, left_3 = _net(of("specified"))
    if any(c.association_taxed_at == "highest_rate" for c in t.association_shares):
        warnings.append("A share of an association that pays tax at the highest rate was left out of total income (s.86)")
    lines = {
        "businesses": [p.lines for p in profits], "head_office_expenses_not_allowed": office,
        "presumptive": {"44AD": presumed.business, "44ADA": presumed.profession, "44AE": presumed.goods_carriages, "non_resident": presumed.non_resident},
        "interest_and_pay_from_firms": firms, "exempt_share_of_firms_profit": sum(f.share_of_profit for f in t.firms),
        "share_of_associations": associations, "closed_businesses": closed,
        "ordinary_profit_or_loss": ordinary + (0 if can_lose else presumed.total), "speculation_profit_or_loss": speculation,
        "specified_business_profit_or_loss": specified, "depreciation_not_absorbed": left + left_2 + left_3}
    return BusinessIncome(
        ordinary, 0 if can_lose else presumed.total, speculation, specified, left + left_2 + left_3,
        can_lose and any(x.kind in ("mineral_oil", "electronics") for x in t.non_resident_businesses), sum(p.farm for p in profits), [g for p in profits for g in p.gains],
        sum(p.capital_35ad - p.depreciation_without_35ad for p in profits), sum(max(0, a.share) for a in counted if a.association_taxed_at == "ordinary_rates"),
        presumed.due_in_march, {i: p.net - p.depreciation for i, p in enumerate(profits)}, lines)
