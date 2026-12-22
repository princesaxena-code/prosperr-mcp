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


def tax_on_income(income: int, total_income: int, regime: str, age: int) -> tuple[int, int, int]:
    """(slab tax, 87A rebate, cess). `income` is what the slabs apply to; `total_income` adds the
    tax-free LTCG, which is left out of the new regime's Rs 12 lakh test but counts in the old
    regime's Rs 5 lakh test (validation rules 191 and 23)."""
    rules = RULES[regime]
    slab, limit, rebate = slab_tax(income, slabs_for(regime, age)), rules["rebate_income_limit"], 0
    if (total_income if regime == "old" else income) <= limit:
        rebate = min(slab, rules["rebate_max"])
    elif rules["rebate_marginal_relief"]:
        rebate = max(0, slab - (income - limit))
    return slab, rebate, pct(slab - rebate, RULES["cess_percent"])
