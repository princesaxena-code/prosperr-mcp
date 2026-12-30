"""The exempt part of payments on retirement or leaving: s.10(10) to 10(10C); s.19(1) of the new Act. The formulas are the same in both.
The limits that cover all employers together (gratuity, leave, voluntary retirement) are applied in income.py."""
from fractions import Fraction

from .common import RULES, nearest
from .models import RetirementPay, Salary

GOVERNMENT = ("central_government", "state_government")


def _years(years: int, extra_months: int) -> int:
    """A part above six months counts as a year, in the Gratuity Act and in the Industrial Disputes Act."""
    return years + (extra_months > 6)


def _gratuity(g) -> int:
    if g.under_gratuity_act:  # s.4(2) of the 1972 Act: 15 days' wages a year, with 26 working days in a month
        return min(g.received, nearest(Fraction(g.monthly_salary * 15 * _years(g.years, g.extra_months), 26)))
    return min(g.received, nearest(Fraction(g.monthly_salary * g.years, 2)))


def _leave(x) -> int:
    """At most ten months' salary, and leave of at most 30 days for each year of service."""
    return min(x.received, nearest(Fraction(x.monthly_salary * min(x.days_unused, 30 * x.years), 30)), x.monthly_salary * 10)


def _pension(p) -> int:
    return p.received if p.wholly_exempt else min(p.received, nearest(Fraction(p.value_of_whole_pension, 3 if p.got_gratuity else 2)))


def _retrenchment(r) -> int:
    if r.approved_scheme:
        return r.received
    return min(r.received, r.fifteen_days_average_pay * _years(r.years, r.extra_months), RULES["retirement_exempt_limits"]["retrenchment"])


def with_exempt_retirement_pay(s: Salary, warnings: list) -> Salary:
    b = s.retirement_benefits
    if not b:
        return s
    government = s.employer_category in GOVERNMENT
    exempt, no_limit = {}, 0
    if b.gratuity:
        if b.gratuity.under_government_rules and not government:
            no_limit = b.gratuity.received
        else:
            exempt["gratuity"] = b.gratuity.received if government else _gratuity(b.gratuity)
    if b.leave_encashment:
        exempt["leave_encashment"] = b.leave_encashment.received if government else _leave(b.leave_encashment)
    if b.commuted_pension:
        exempt["commuted_pension"] = b.commuted_pension.received if government else _pension(b.commuted_pension)
    if b.retrenchment:
        exempt["retrenchment"] = _retrenchment(b.retrenchment)
    if b.voluntary_retirement and not b.voluntary_retirement_exempt_earlier:
        exempt["voluntary_retirement"] = b.voluntary_retirement
    pay = RetirementPay(**exempt, gratuity_exempt_earlier=b.gratuity_exempt_earlier, leave_encashment_exempt_earlier=b.leave_encashment_exempt_earlier)
    warnings.append(f"Of Rs {b.received} received on retirement or leaving, Rs {pay.total + no_limit} is within the formulas of s.10(10) to 10(10C)")
    return s.model_copy(update={"retirement_pay": pay, "retirement_benefits": None,
                                "exempt_allowances_both_regimes": s.exempt_allowances_both_regimes + pay.total + no_limit})
