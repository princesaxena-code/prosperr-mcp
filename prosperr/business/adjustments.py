"""From the profit in the books to the profit of the Income-tax Act, before depreciation: s.28 to 43CB. Each function returns its lines, all positive."""
from datetime import date
from fractions import Fraction

from ..basis import rupees
from ..common import RULES, to_date
from .expense_models import AddedIncome, AlsoAllowed, EmployeesFundShare, ExemptIncomeExpense, NotAllowed, SpreadExpense, UnpaidDue
from .models import TaxedElsewhere

IN_FULL = ("personal", "capital", "not_for_business", "penalties_and_offences", "income_tax", "tds_not_paid_non_residents", "salary_abroad_without_tds",
           "tax_on_employees_perquisites", "too_much_to_relatives", "cash_payments", "gratuity_provision", "unapproved_funds", "expected_losses",
           "provisions_and_reserves", "interest_before_use", "other")


def _part(amount, percent) -> int:
    return rupees(Fraction(amount) * Fraction(str(percent)) / 100)


def _filled(lines: dict) -> dict:
    return {name: amount for name, amount in lines.items() if amount}


def taxed_elsewhere(x: TaxedElsewhere) -> int:
    """Net income to take off the profit, as other heads or exempt income."""
    return (x.salary + x.house_property + x.capital_gains + x.dividend_and_interest + x.crypto_and_flat_rates + x.exempt
            + x.presumptive_or_partner - x.expenses_for_them)


def expense_of_exempt_income(x: ExemptIncomeExpense) -> int:
    """s.14A with Rule 8D(2): direct expenses and 1% of the average investment, up to all expenses claimed."""
    return min(x.direct_expenses + _part(x.average_investment, RULES["business"]["exempt_income_expense_percent"]), x.expenses_claimed)


def not_allowed(x: NotAllowed) -> dict:
    r = RULES["business"]
    lines = {name: getattr(x, name) for name in IN_FULL}
    lines["tds_not_paid_residents"] = _part(x.tds_not_paid_residents, r["tds_resident_percent"])  # s.40(a)(ia)
    lines["employer_nps"] = max(0, x.employer_nps - _part(x.employer_nps_salaries, r["employer_nps_percent"]))  # s.36(1)(iva)
    if x.to_exempt_income:
        lines["to_exempt_income"] = expense_of_exempt_income(x.to_exempt_income)
    return _filled(lines)


def _paid_in_time(d: UnpaidDue, due: date) -> bool:
    """s.43B, first proviso: by the due date of the return. For micro and small suppliers only payment within the year or the time limit helps."""
    if d.paid_on is None:
        return False
    if d.kind == "micro_or_small_supplier":
        return d.paid_on <= max(d.supplier_time_limit, to_date(RULES["fy_end"]))
    return d.paid_on <= due


def unpaid(dues: list[UnpaidDue], funds: list[EmployeesFundShare], due: date) -> dict:
    """What is added back for being unpaid. The employees' share has its own rule: s.2(24)(x) with 36(1)(va)."""
    by_return = RULES["business"]["employee_fund_by"] == "due_date_of_return"
    late = sum(f.amount for f in funds if f.credited_on is None or f.credited_on > (due if by_return else f.due_on))
    return _filled({"dues_unpaid_43B": sum(d.amount for d in dues if not _paid_in_time(d, due)), "employees_fund_share_late": late})


def added_income(x: AddedIncome) -> dict:
    lines = {name: getattr(x, name) for name in type(x).model_fields if name != "property_sold"}
    tolerance = RULES["business"]["stamp_value_tolerance_percent"]
    lines["property_below_stamp_value"] = sum(p.stamp_value - p.price for p in x.property_sold if p.stamp_value * 100 > p.price * tolerance)  # s.43CA
    return _filled(lines)


def _spread_part(x: SpreadExpense, resident: bool, warnings: list) -> int:
    r = RULES["business"]
    if x.kind in ("preliminary", "minerals") and not resident:
        warnings.append("Preliminary and mineral prospecting expenses are spread over the years only for residents (s.35D, 35E)")
        return 0
    if x.kind == "preliminary":
        p = r["preliminary_expenses"]
        base, years = min(x.spent, _part(x.project_cost, p["project_cost_percent"])), p["years"]
    else:
        base, years = x.spent, r["voluntary_retirement_years" if x.kind == "voluntary_retirement" else "minerals_years"]
    part = rupees(Fraction(base, years)) if x.year_number <= years else 0
    return min(part, max(0, x.income_from_mine)) if x.kind == "minerals" else part


def also_allowed(x: AlsoAllowed, regime: str, resident: bool, warnings: list) -> dict:
    """Net deductions to take off. A line can be negative: an amount in the books that this regime does not allow."""
    barred = [r for r in x.research if regime == "new" and r.kind != "own_research"]
    if barred:
        warnings.append("Donations for research and farm extension projects are not deducted in the new regime (s.115BAC(2))")
    lines = {
        "earlier_dues_now_paid": x.earlier_dues_now_paid, "earlier_tds_now_paid": x.earlier_tds_now_paid,
        "research": sum((0 if r in barred else r.amount) - r.in_books for r in x.research),
        "spread_expenses": sum(_spread_part(s, resident, warnings) - s.in_books for s in x.spread),
        "accounting_standards": x.accounting_standards, "other": x.other}
    return _filled(lines)


def special_accounts(x: AlsoAllowed, profit: int, regime: str, warnings: list) -> int:
    """s.33AB and 33ABA: the deposit, up to 40% or 20% of the profit before it."""
    if not (x.tea_coffee_rubber_deposit or x.site_restoration_deposit):
        return 0
    if regime == "new":
        warnings.append("Deposits u/s 33AB and 33ABA are not deducted in the new regime (s.115BAC(2))")
        return 0
    r, profit = RULES["business"], max(0, profit)
    return (min(x.tea_coffee_rubber_deposit, _part(profit, r["tea_deposit_percent"]))
            + min(x.site_restoration_deposit, _part(profit, r["site_restoration_percent"])))
