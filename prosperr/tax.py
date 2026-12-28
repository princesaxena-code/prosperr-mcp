"""Age, slabs, rebate u/s 87A and cess."""
from datetime import date
from fractions import Fraction

from .basis import on_portal, percent_of, rupees
from .common import RULES, to_date


def age_during_year(dob: date) -> int:
    """Highest age reached in the year. A birthday on 1 April counts as reached on
    31 March (CBDT Circular 28/2016)."""
    end = to_date(RULES["fy_end"])
    age = end.year - dob.year - ((dob.month, dob.day) > (end.month, end.day))
    return age + (1 if (dob.month, dob.day) == (4, 1) else 0)


def slabs_for(regime: str, age: int) -> list:
    if regime == "new":
        return RULES["new"]["slabs"]
    return RULES["old"]["slabs_80_plus" if age >= 80 else "slabs_60_to_79" if age >= 60 else "slabs_below_60"]


def slab_tax(income, slabs: list):
    paise, lower = 0, 0
    for upper, rate in slabs:
        top = income if upper is None else min(income, upper)
        if top > lower:
            paise += (top - lower) * rate
        if upper is None or income <= upper:
            break
        lower = upper
    return rupees(Fraction(paise) / 100)


def rebate_87a(slab, special, income, total_income, regime: str):
    """Rebate against `slab`, the tax at slab rates, and `special`, the tax at special rates that counts for it.

    Old regime: all tax, if total income is up to Rs 5 lakh. New regime: total income decides, clause (b) compares the whole tax with the
    income above Rs 12 lakh, and only tax at slab rates is rebated (second proviso). The portal looks there at `income`, taxed at slab rates."""
    rules = RULES[regime]
    if regime == "new" and on_portal():
        special, total_income = 0, income
    above, rebatable = total_income - rules["rebate_income_limit"], slab + special if regime == "old" else slab
    if above <= 0:
        return min(rebatable, rules["rebate_max"])
    return min(rebatable, max(0, slab + special - above)) if rules["rebate_marginal_relief"] else 0


def tax_on_income(income: int, total_income: int, regime: str, age: int) -> tuple:
    """(slab tax, 87A rebate, cess). `income` is what the slabs apply to; `total_income` adds the tax-free LTCG."""
    slab = slab_tax(income, slabs_for(regime, age))
    rebate = rebate_87a(slab, 0, income, total_income, regime)
    return slab, rebate, percent_of(slab - rebate, RULES["cess_percent"])
