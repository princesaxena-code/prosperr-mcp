"""Interest u/s 234A, 234B and 234C, and the fees u/s 234F and 234-I."""
from collections.abc import Callable
from datetime import date
from typing import NamedTuple

from .common import RULES, month_number, one_percent, tiered_fee, to_date
from .models import CommonFacts


class TaxPosition(NamedTuple):
    """What interest and fees depend on, once net tax is known."""
    tax: int
    tax_by_instalment: Callable[[int], int]  # tax leaving out income such as dividend that arose after instalment 0, 1, 2 or 3
    age: int
    total_income: int
    gti: int
    exemption: int
    must_file: bool = False  # for a reason other than the income
    need_not_file: bool = False  # whatever the income: s.115A(5) and 115G


def _must_file(t: CommonFacts, position: TaxPosition) -> bool:
    """s.139(1): income above the exemption limit, or a condition of the seventh proviso and Rule 12AB."""
    limit = RULES["must_file_tds_tcs"]["senior" if position.age >= 60 else "others"]
    if position.need_not_file:
        return False
    return position.must_file or position.gti > position.exemption or t.tds_tcs >= limit or t.meets_other_filing_condition


def _late_filing_fee(t: CommonFacts, position: TaxPosition) -> int:
    """s.234F, by the date of the first return. Only someone required to file pays it."""
    late = t.filing_date > to_date(RULES["due_date"])
    return tiered_fee(RULES["late_fee"], position.total_income) if late and _must_file(t, position) else 0


def must_pay_advance_tax(position: TaxPosition, assessed: int) -> bool:
    """Resident seniors without business income need not pay advance tax (s.207)."""
    return position.age < 60 and assessed >= RULES["advance_tax"]["threshold"]


def instalment_interest(t: CommonFacts, assessed: int, tax_by_instalment: Callable[[int], int]) -> int:
    """s.234C. Income that could not be foreseen, such as dividend, counts only from the instalment after it arose, if the whole tax
    on it was then paid in the remaining instalments or by 31 March (first proviso)."""
    total, advance, relief = 0, sum(p.amount for p in t.advance_tax), True
    for i, q in reversed(list(enumerate(RULES["advance_tax"]["instalments"]))):  # from March back: tax on later income left unpaid ends the relief for all before
        paid = sum(p.amount for p in t.advance_tax if p.paid_on <= to_date(q["pay_by"]))
        due_tax = max(0, tax_by_instalment(i) - t.tds_tcs)
        # The Act does not say which tax a payment is for. What was paid after this instalment, or beyond the other tax before it, counts
        # for the later income. Less than Rs 100 short is as good as paid, as interest runs only on full hundreds (Rule 119A).
        paid_for_later_income = advance - paid + max(0, paid - due_tax)
        relief = relief and not one_percent(assessed - due_tax - paid_for_later_income)
        due_tax = due_tax if relief else assessed
        if paid * 100 < due_tax * q["safe_percent"]:
            total += one_percent(due_tax * q["required_percent"] // 100 - paid) * q["months"]
    return total


def interest_and_fee(t: CommonFacts, position: TaxPosition, refiled_on: date | None = None, revised: bool = False) -> dict:
    """Interest u/s 234A/B/C (1% simple, Rule 119A rounding), the 234F fee and, on a `revised`
    return, the 234-I fee. 234A and 234F go by the date of the first return; 234B runs up to
    the return being computed, which is `refiled_on` if it is not the first."""
    due, filed_on = to_date(RULES["due_date"]), refiled_on or t.filing_date
    fee, fee_i, fee_i_after = _late_filing_fee(t, position), 0, to_date(RULES["revised_return"]["free_until"])
    if revised and filed_on > fee_i_after:
        fee_i = tiered_fee(RULES["revised_return"]["fee"], position.total_income)

    assessed = max(0, position.tax - t.tds_tcs)
    advance = sum(p.amount for p in t.advance_tax)
    liable = must_pay_advance_tax(position, assessed)
    charge_b = liable and advance * 100 < assessed * 90
    shortfall = max(0, assessed - advance)
    i234c = instalment_interest(t, assessed, position.tax_by_instalment) if liable else 0

    # Walk month by month from April 2026. A self-assessment payment first clears the
    # fee and interest due so far, then reduces the tax on which later interest runs.
    i234a = i234b = applied = to_principal = principal_by_due = 0
    payments = sorted(t.self_assessment_tax, key=lambda p: p.paid_on)
    for month in range(month_number(to_date(RULES["fy_end"])) + 1, month_number(filed_on) + 1):
        if charge_b:
            i234b += one_percent(shortfall - to_principal)
        if month_number(due) < month <= month_number(t.filing_date):
            i234a += one_percent(shortfall - principal_by_due)
        for p in (p for p in payments if month_number(p.paid_on) == month):
            fee_due = (fee if p.paid_on > due else 0) + (fee_i if p.paid_on > fee_i_after else 0)
            charges = max(0, fee_due + i234a + i234b + i234c - applied)
            to_charges = min(p.amount, charges)
            applied += to_charges
            to_principal += p.amount - to_charges
            if p.paid_on <= due:
                principal_by_due = to_principal
    out = {"interest_234A": i234a, "interest_234B": i234b, "interest_234C": i234c, "fee_234F": fee}
    return {**out, "fee_234I": fee_i} if revised else out


def warn_dividend(t: CommonFacts, interest_234c: int, warnings: list) -> None:
    if interest_234c and t.other_sources.dividend and t.other_sources.dividend_by_period is None:
        warnings.append("234C may be overstated: give dividend_by_period. Dividend received after an instalment date is left out of it if its tax was "
                        "paid in the remaining instalments or by 31 Mar 2026")
