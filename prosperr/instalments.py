"""Interest u/s 234C for late instalments of advance tax: as the department's utility works it out, and by the words of the Act."""
from collections.abc import Callable
from fractions import Fraction

from .common import RULES, nearest, one_percent, pct, to_date
from .models import CommonFacts

TaxByInstalment = Callable[[int], int]  # tax on the income that had arisen by instalment 0, 1, 2 or 3, or by 31 March (4)


def _paid(t: CommonFacts, last_day: str) -> int:
    return sum(p.amount for p in t.advance_tax if p.paid_on <= to_date(last_day))


def tax_at_years_rates(before_rebate: int, year: dict) -> int:
    """Tax with cess on part of the year's income, as the utility takes it for an instalment: the surcharge is in the year's
    proportion, and the whole rebate of the year is taken off. `year` has the lines of the whole year."""
    share = Fraction(year.get("surcharge", 0), year["tax_after_rebate"] or 1)
    return nearest(max(Fraction(0), before_rebate * (1 + share) - year["rebate_87A"]) * (100 + RULES["cess_percent"]) / 100)


def _instalments(one_only: bool) -> list[tuple[int, dict]]:
    every = list(enumerate(RULES["advance_tax"]["instalments"]))
    return every[-1:] if one_only else every


def interest_on_portal(t: CommonFacts, tax: TaxByInstalment) -> int:
    """As in the department's utility: income such as gains and dividends counts only from the instalment after it arose, whether or not
    its tax was paid. Income u/s 44AD and 44ADA counts from March, and other income of the same person from June. Tax on income after 15 March bears 1% if it was not paid by 31 March."""
    total = due = paid = 0
    for i, q in _instalments(False):
        due, paid = max(0, tax(i) - t.tds_tcs), _paid(t, q.get("portal_counts_until", q["pay_by"]))
        if paid < pct(due, q["safe_percent"]):
            total += one_percent(pct(due, q["required_percent"]) - paid) * q["months"]
    later = max(0, tax(4) - t.tds_tcs) - due
    return total + one_percent(later - (_paid(t, RULES["fy_end"]) - paid) - max(0, paid - due))


def interest_by_the_act(t: CommonFacts, assessed: int, tax: TaxByInstalment, one_only: bool = False) -> int:
    """s.234C(1), first proviso: later income is left out of an instalment only if the whole tax on it was then paid in the remaining
    instalments or by 31 March. `one_only`: s.234C(1)(b), where the whole tax is due by 15 March."""
    total, advance, relief = 0, _paid(t, RULES["fy_end"]), True
    for i, q in reversed(_instalments(one_only)):  # from March back: tax on later income left unpaid ends the relief for all before
        paid, due = _paid(t, q["pay_by"]), max(0, tax(i) - t.tds_tcs)
        # The Act does not say which tax a payment is for. What was paid after this instalment, or beyond the other tax before it, counts
        # for the later income. Less than Rs 100 short is as good as paid, as interest runs only on full hundreds (Rule 119A).
        relief = relief and not one_percent(assessed - due - (advance - paid) - max(0, paid - due))
        due = due if relief else assessed
        if paid * 100 < due * q["safe_percent"]:
            total += one_percent(due * q["required_percent"] // 100 - paid) * q["months"]
    return total
