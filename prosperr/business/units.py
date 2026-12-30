"""Deductions on the profits of units and for new employees: s.10AA, 80-IA to 80-IE, 80JJA, 80JJAA and 80LA."""
from datetime import date
from fractions import Fraction

from ..basis import rupees
from ..common import RULES, in_words, to_date
from .unit_models import SezUnit, UnitProfit

SECTIONS = {"power": "80-IA", "telecom": "80-IA", "industrial_park": "80-IA", "sez_developer": "80-IAB", "food_processing": "80-IB", "housing_project": "80-IBA",
            "rental_housing": "80-IBA", "north_east": "80-IE", "biodegradable_waste": "80JJA", "ifsc_unit": "80LA"}


def _year_number(began_on: date) -> int:
    """1 in the financial year in which it began."""
    end = to_date(RULES["fy_end"])
    return end.year - (began_on.year + (began_on.month > 3)) + 1


def _percent(steps: list, number: int) -> int:
    """`steps` has [last year, per cent]: for example 100% up to the fifth year, then 30% up to the tenth."""
    return next((percent for last, percent in steps if number <= last), 0)


def _add_years(d: date, years: int) -> date:
    try:
        return d.replace(year=d.year + years)
    except ValueError:  # 29 February
        return d.replace(year=d.year + years, day=28)


def _refusal(u: UnitProfit, new_regime: bool, on_time: bool, due: date) -> str | None:
    r, number, section = RULES["units"], _year_number(u.began_on), SECTIONS[u.kind]
    if new_regime and u.kind != "ifsc_unit":
        return "the new regime does not allow it (s.115BAC(2))"
    if not on_time:
        return f"the return is after {in_words(due)} (s.80AC)"
    if not u.audit_report_filed and u.kind != "biodegradable_waste":
        return "it needs an accountant's report"
    if u.kind in ("housing_project", "rental_housing"):
        first, last = (to_date(d) for d in r["housing_approved"])
        if not first <= u.began_on <= last:
            return f"the project was not approved between {in_words(first)} and {in_words(last)}"
        done_by = _add_years(u.began_on, r["housing_years_to_complete"])
        late = u.completed_on > done_by if u.completed_on else to_date(RULES["fy_end"]) > done_by
        return f"the project was not completed by {in_words(done_by)}, five years from its approval" if u.kind == "housing_project" and late else None
    if before := r["begun_before"].get(u.kind):
        if u.began_on >= to_date(before):
            return f"it is only for those that began before {in_words(before)}"
    if start := r["begun_from"].get(u.kind):
        if u.began_on < to_date(start):
            return f"it is only for those that began from {in_words(start)}"
    window = r["out_of_years"].get(u.kind)
    # Where the law gives no choice of years, the years run on from the first whether or not the deduction was claimed.
    counted = u.claim_number if window else number
    if number < 1 or (window and number > window) or not _percent(r["years"][u.kind], counted):
        return f"its years are over (s.{section})"
    return None


def unit_deductions(units: list[UnitProfit], regime: str, on_time: bool, due: date, warnings: list) -> dict:
    out: dict = {}
    for u in units:
        section = SECTIONS[u.kind]
        if refusal := _refusal(u, regime == "new", on_time, due):
            warnings.append(f"{section} not allowed for {u.kind.replace('_', ' ')}: {refusal}")
            continue
        number = u.claim_number if u.kind in RULES["units"]["out_of_years"] else _year_number(u.began_on)
        out[section] = out.get(section, 0) + rupees(Fraction(u.profit * _percent(RULES["units"]["years"][u.kind], number), 100))
    return out


def new_employee_deduction(t, audited: bool, on_time: bool, due: date, warnings: list) -> int:
    """s.80JJAA: 30% of the pay of new employees for three years, in both regimes."""
    r = RULES["units"]
    if not t.new_employees:
        return 0
    refusal = ("it is only for those whose accounts must be audited u/s 44AB" if not audited else f"the return is after {in_words(due)} (s.80AC)" if not on_time
               else "Form 10DA is needed" if not t.new_employees_report_filed else None)
    if refusal:
        warnings.append(f"80JJAA not allowed: {refusal}")
        return 0
    return rupees(Fraction(sum(x.pay for x in t.new_employees) * r["new_employee_percent"], 100))


def sez_deduction(units: list[SezUnit], regime: str, on_time: bool, due: date, warnings: list) -> int:
    """s.10AA. The caller limits it to the total income."""
    r, total = RULES["units"], 0
    for u in units:
        number = _year_number(u.began_on)
        percent = _percent(r["sez_years"], number) if number >= 1 else 0
        refusal = ("the new regime does not allow it (s.115BAC(2))" if regime == "new" and not r["sez_in_new_regime"]
                   else f"the return is after {in_words(due)}" if not on_time else f"the unit did not begin before {in_words(r['sez_begun_before'])}" if u.began_on >= to_date(r["sez_begun_before"])
                   else "its fifteen years are over" if not percent else None)
        if refusal:
            warnings.append(f"Deduction u/s 10AA not allowed: {refusal}")
            continue
        if regime == "new":
            warnings.append("Deduction u/s 10AA was allowed in the new regime, as the Finance Act, 2026 took it off the list of barred deductions. The portal's treatment is not known yet: "
                            "check with a tax professional before filing")
        if u.began_on >= to_date(r["sez_begun_before"]).replace(year=2020):
            warnings.append("s.10AA covers units that began by 31 March 2020. One that began in the year after it counts only if its letter of approval was issued by 31 March 2020, "
                            "under the extra time given in 2020: check the letter")
        of_export = Fraction(u.profit * u.export_turnover, u.total_turnover)  # s.10AA(7)
        allowed = rupees(of_export * percent / 100)
        total += min(allowed, u.put_into_reserve) if number > r["sez_years"][1][0] else allowed
    return total
