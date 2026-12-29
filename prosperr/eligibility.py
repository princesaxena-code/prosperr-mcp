"""Whether a return can be filed: the form's own conditions, and the date checks common to every form."""
from datetime import date

from .common import RULES, in_words, to_date
from .forms import form_of
from .models import CommonFacts


def eligibility_issues(t: CommonFacts, last_payment_date: date | None = None, late_first_return_allowed: bool = False) -> list[str]:
    """`last_payment_date` is the latest date a self-assessment challan can carry: the filing date
    of the return being computed, or of the earlier return in the case of an updated return.
    `late_first_return_allowed` is for the returns that can be a first return after the last date for a belated one."""
    paid_up_to = last_payment_date or t.filing_date
    checks = [
        (t.filing_date > to_date(RULES["belated_last_date"]) and not late_first_return_allowed,
         f"A first return after {in_words(RULES['belated_last_date'])} must be an updated return (compute_updated_return), or be filed in reply to a "
         "notice or with permission (compute_special_return)"),
        (t.filing_date <= to_date(RULES["fy_end"]), f"Filing date must be after {in_words(RULES['fy_end'])}"),
        (any(not to_date(RULES["fy_start"]) <= p.paid_on <= to_date(RULES["fy_end"]) for p in t.advance_tax),
         f"Advance tax dates must fall between {in_words(RULES['fy_start'])} and {in_words(RULES['fy_end'])}"),
        (any(not to_date(RULES["fy_end"]) < p.paid_on <= paid_up_to for p in t.self_assessment_tax),
         f"Self-assessment tax dates must be after {in_words(RULES['fy_end'])} and not after the date of the return they were claimed in"),
    ]
    return form_of(t).issues(t) + [message for failed, message in checks if failed]
