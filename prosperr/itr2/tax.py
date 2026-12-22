"""Tax on total income: slab tax with agricultural income, rebate, surcharge with marginal relief, and cess."""
from fractions import Fraction
from typing import NamedTuple

from ..common import RULES, pct
from ..tax import rebate_87a, slab_tax, slabs_for


class Income(NamedTuple):
    total: int  # total income
    dividend: int = 0  # part of it on which surcharge is limited to 15%
    agricultural: int = 0  # net agricultural income, on top of total income


class Tax(NamedTuple):
    slab: int  # on total income, or on total plus agricultural income
    agricultural_relief: int  # tax on agricultural income plus the basic exemption, taken out again
    rebate: int
    on_dividend: Fraction  # the dividend's share

    @property
    def after_rebate(self) -> int:
        return self.slab - self.agricultural_relief - self.rebate


def nearest(x: Fraction) -> int:
    """To the nearest rupee, half up."""
    return int(x + Fraction(1, 2))


def tax_before_surcharge(income: Income, regime: str, age: int) -> Tax:
    slabs, relief, agricultural = slabs_for(regime, age), 0, income.agricultural
    exemption, plain = slabs[0][0], slab_tax(income.total, slabs)
    slab = plain
    # FA 2026 s.2(2): agricultural income above Rs 5,000 counts only if the other income is above the exemption.
    if agricultural > RULES["agricultural_income_limit"] and income.total > exemption:
        slab, relief = slab_tax(income.total + agricultural, slabs), slab_tax(agricultural + exemption, slabs)
    rebate = rebate_87a(slab - relief, income.total, income.total, regime)
    # The Act does not say how to split the slab tax: the utility gives dividends their share of the tax without agricultural income.
    on_dividend = Fraction(plain * min(income.dividend, income.total), income.total or 1)
    return Tax(slab, relief, rebate, on_dividend)


def surcharge(income: Income, tax: Tax, regime: str) -> Fraction:
    """FA 2026 s.2(4) table row 10 (new regime) and First Schedule Paragraph F (old). The rates above 15% look only at income
    other than dividends, and never apply to the tax on dividends."""
    rates, limit = RULES[regime]["surcharge"], RULES["surcharge_limit_on_dividends_and_gains"]
    base = max((rate for floor, rate in rates if rate <= limit and income.total > floor), default=0)
    high = max((rate for floor, rate in rates if rate > limit and income.total - income.dividend > floor), default=base)
    return (tax.on_dividend * base + (tax.after_rebate - tax.on_dividend) * high) / 100


def surcharge_after_relief(income: Income, tax: Tax, before: int, regime: str, age: int) -> int:
    """Marginal relief, FA 2026 s.2(5) and Paragraph F: tax and surcharge cannot exceed those on Rs 50 lakh (or 1, 2 or
    5 crore) by more than the income above that amount."""
    floor = max((f for f, _ in RULES[regime]["surcharge"] if income.total > f), default=None)
    if floor is None:
        return before
    lower = income._replace(total=floor)
    # As in the utility, the dividend keeps the tax share it has in the full income.
    at_floor = tax_before_surcharge(lower, regime, age)._replace(on_dividend=tax.on_dividend)
    most = at_floor.after_rebate + surcharge(lower, at_floor, regime) + income.total - floor
    return nearest(min(Fraction(before), max(Fraction(0), most - tax.after_rebate)))


def tax_lines(income: Income, regime: str, age: int) -> dict:
    """Every line from slab tax to tax with cess."""
    tax = tax_before_surcharge(income, regime, age)
    before = nearest(surcharge(income, tax, regime))
    after = surcharge_after_relief(income, tax, before, regime, age)
    cess = pct(tax.after_rebate + after, RULES["cess_percent"])
    return {"tax_at_slab_rates": tax.slab, "relief_on_agricultural_income": tax.agricultural_relief, "rebate_87A": tax.rebate,
            "tax_after_rebate": tax.after_rebate, "surcharge_before_relief": before, "marginal_relief": before - after,
            "surcharge": after, "cess": cess, "tax_with_cess": tax.after_rebate + after + cess}
