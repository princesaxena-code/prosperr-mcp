"""Tax on an eligible start-up's shares that can be paid later: s.17(2)(vi), 191(2) and 192(1C)."""
from fractions import Fraction

from ..basis import percent_of, rupees
from ..common import RULES
from .heads import Heads
from .losses import Result
from .minimum_tax import MinimumTax
from .models import Itr2Taxpayer
from .tax import Income


def deferred_tax(t: Itr2Taxpayer, heads: Heads, losses: Result, income: Income, exemption: int, lines: dict, minimum: MinimumTax) -> int:
    """The part of this year's tax that belongs to the shares. The Act does not give a formula; this is the utility's: their
    share of slab tax, with its surcharge and cess."""
    if income.at_slab_rates <= exemption:
        return 0
    slab_income = income.at_slab_rates + (income.agricultural if income.agricultural > RULES["agricultural_income_limit"] else 0)
    # losses are taken as set against salary last, except for dividend, whose surcharge limit is worth more
    value = min(t.startup_shares.value_taxed_this_year, heads.salary_income, losses.pools.get("salary", losses.pools["other_heads"] - income.dividend), slab_income)
    if minimum.tax > lines["tax_with_cess"]:
        before_cess = Fraction(minimum.before_cess * value, minimum.income)
        return rupees(before_cess + rupees(before_cess * RULES["cess_percent"] / 100))
    share = Fraction(value, slab_income)
    slab = rupees((lines["tax_at_slab_rates"]) * share)
    special = sum(x["tax"] for name, x in lines["tax_at_special_rates"].items() if name != "unexplained")
    fixed = percent_of(lines["tax_at_special_rates"].get("unexplained", {}).get("tax", 0), RULES["special_rates"]["unexplained"]["fixed_surcharge"])
    surcharge = rupees(Fraction((lines["surcharge"] - fixed) * slab, lines["tax_at_slab_rates"] + special or 1))
    relief = rupees(Fraction(lines["relief_on_agricultural_income"] * slab, lines["tax_at_slab_rates"] or 1))
    before_cess = slab + surcharge - relief
    return min(before_cess + percent_of(before_cess, RULES["cess_percent"]), lines["tax_with_cess"])
