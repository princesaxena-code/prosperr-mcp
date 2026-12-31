"""Relief when arrears, gratuity or the like push income into higher rates: s.89 and Rule 21A; s.157 and Rule 73 from April 2026."""
from collections.abc import Callable
from fractions import Fraction

from .common import nearest
from .models import CommonFacts
from .salary_models import LateSalary


def _tax(result: dict) -> int | None:
    """Tax with surcharge and cess, before any relief."""
    if "tax_after_rebate" not in result:
        return None
    return result["tax_after_rebate"] + result.get("surcharge", 0) + result["cess"]


def _without(t: CommonFacts, x: LateSalary) -> CommonFacts:
    if x.of_family_pension:
        o = t.other_sources
        return t.model_copy(update={"other_sources": o.model_copy(update={"family_pension": o.family_pension - x.amount})})
    left, salaries = x.amount, []
    for s in t.salaries:
        taken = min(left, s.gross_salary)
        left -= taken
        salaries.append(s.model_copy(update={"gross_salary": s.gross_salary - taken}))
    return t.model_copy(update={"salaries": salaries})


def _relief(x: LateSalary, tax: int, total_income: int, tax_without: Callable[[], int]) -> int:
    if x.kind == "arrears":
        return max(0, tax - tax_without() - sum(y.tax_with_addition - y.tax for y in x.earlier_years))
    if not x.earlier_years or not total_income:
        return 0
    share = Fraction(x.amount, len(x.earlier_years))
    earlier = sum(y.tax_with_addition / (y.total_income + share) for y in x.earlier_years if y.total_income + share) / len(x.earlier_years)
    return max(0, nearest(x.amount * (Fraction(tax, total_income) - Fraction(earlier))))


def with_relief(t: CommonFacts, regime: str, income_and_tax: Callable, warnings: list) -> CommonFacts:
    """The taxpayer with s.89 relief for this regime. `income_and_tax` is that of the form."""
    if not t.late_salary:
        return t
    result = income_and_tax(t, regime)[0]
    tax = _tax(result)
    if tax is None:
        return t
    relief = 0
    for x in t.late_salary:
        if x.kind == "compensation" and any(s.retirement_pay and s.retirement_pay.voluntary_retirement for s in t.salaries):
            warnings.append("No relief u/s 89 on the compensation: a voluntary retirement payment is exempt in this return, and only one of the two is allowed")
            continue
        relief += _relief(x, tax, result["total_income"], lambda: _tax(income_and_tax(_without(t, x), regime)[0]) or 0)
    warnings.append(f"Relief u/s 89 comes to Rs {nearest(relief)}. It is allowed only if Form 10E is filed, and it rests on the earlier years' tax as entered")
    return t.model_copy(update={"relief_section_89": relief})
