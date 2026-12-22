"""Who can use ITR-1, and the date checks common to every kind of return."""
from datetime import date

from .common import RULES, to_date
from .models import Taxpayer


def eligibility_issues(t: Taxpayer, last_payment_date: date | None = None, late_first_return_allowed: bool = False) -> list[str]:
    """`last_payment_date` is the latest date a self-assessment challan can carry: the filing date
    of the return being computed, or of the earlier return in the case of an updated return.
    `late_first_return_allowed` is for the returns that can be a first return after 31 Dec 2026."""
    paid_up_to = last_payment_date or t.filing_date
    checks = [
        (not t.resident_ordinarily, "Not resident and ordinarily resident: use ITR-2"),
        (t.ltcg_112a > RULES["ltcg_112a_limit"], "LTCG u/s 112A above Rs 1.25 lakh: use ITR-2"),
        (t.has_other_capital_gains_or_losses, "Capital gains or losses other than LTCG u/s 112A: use ITR-2"),
        (t.has_business_income, "Business or professional income: use ITR-3 or ITR-4"),
        (t.has_foreign_assets_or_income, "Foreign assets or income: use ITR-2"),
        (t.is_company_director, "Company director: use ITR-2"),
        (t.held_unlisted_shares, "Held unlisted equity shares: use ITR-2"),
        (t.has_brought_forward_loss, "Brought-forward loss: use ITR-2"),
        (t.has_section_5a_or_89a_income, "Income under s.5A or a foreign retirement account (s.89A): use ITR-2"),
        (t.has_lottery_or_other_special_rate_income, "Special-rate income such as lottery: use ITR-2"),
        (t.has_tds_194n_or_deferred_esop_tax, "TDS u/s 194N or deferred ESOP tax: use ITR-2"),
        (len(t.house_properties) > 2, "More than two house properties: use ITR-2"),
        (t.agricultural_income > RULES["agricultural_income_limit"], "Agricultural income above Rs 5,000: use ITR-2"),
        (t.filing_date > to_date(RULES["belated_last_date"]) and not late_first_return_allowed,
         "A first return after 31 Dec 2026 must be an updated return (compute_updated_return), or be filed in reply to a "
         "notice or with permission (compute_special_return)"),
        (t.filing_date <= to_date(RULES["fy_end"]), "Filing date must be after 31 Mar 2026"),
        (any(not to_date(RULES["fy_start"]) <= p.paid_on <= to_date(RULES["fy_end"]) for p in t.advance_tax),
         "Advance tax dates must fall between 1 Apr 2025 and 31 Mar 2026"),
        (any(not to_date(RULES["fy_end"]) < p.paid_on <= paid_up_to for p in t.self_assessment_tax),
         "Self-assessment tax dates must be after 31 Mar 2026 and not after the date of the return they were claimed in"),
    ]
    return [message for failed, message in checks if failed]
