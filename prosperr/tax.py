"""Age, slabs, rebate u/s 87A and cess."""
from datetime import date

from .common import RULES, pct, to_date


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


def slab_tax(income: int, slabs: list) -> int:
    paise, lower = 0, 0
    for upper, rate in slabs:
        top = income if upper is None else min(income, upper)
        if top > lower:
            paise += (top - lower) * rate
        if upper is None or income <= upper:
            break
        lower = upper
    return (paise + 50) // 100


def rebate_87a(tax: int, income: int, total_income: int, regime: str) -> int:
    """Rebate against `tax`. The new regime's Rs 12 lakh test looks at `income`, taxed at slab rates; the old regime's
    Rs 5 lakh test looks at all of `total_income` (ITR-1 validation rules 191 and 23; ITR-2 utility)."""
    rules = RULES[regime]
    limit = rules["rebate_income_limit"]
    if (total_income if regime == "old" else income) <= limit:
        return min(tax, rules["rebate_max"])
    return max(0, tax - (income - limit)) if rules["rebate_marginal_relief"] else 0


def rebate_by_the_act(slab: int, special: int, total_income: int) -> int:
    """New regime's rebate by the words of s.87A: total income decides, clause (b) compares the whole tax with the income above the
    limit, and the rebate covers only tax at slab rates (second proviso). Used for a warning: see act_differences.py."""
    rules = RULES["new"]
    above = total_income - rules["rebate_income_limit"]
    return min(slab, rules["rebate_max"]) if above <= 0 else min(slab, max(0, slab + special - above))


def tax_on_income(income: int, total_income: int, regime: str, age: int) -> tuple[int, int, int]:
    """(slab tax, 87A rebate, cess). `income` is what the slabs apply to; `total_income` adds the tax-free LTCG."""
    slab = slab_tax(income, slabs_for(regime, age))
    rebate = rebate_87a(slab, income, total_income, regime)
    return slab, rebate, pct(slab - rebate, RULES["cess_percent"])
