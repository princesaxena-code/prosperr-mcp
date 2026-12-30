"""Revised return u/s 139(5)."""
from .common import RULES, in_words, to_date
from .eligibility import eligibility_issues
from .forms import old_regime_chosen_by_form
from .models import CommonFacts, RevisedReturn
from .regime import adjust_for_refund_received, both_regimes, due_date, refused


def revised_return_issues(t: CommonFacts, rev: RevisedReturn) -> list[str]:
    checks = [
        (rev.filing_date < t.filing_date, "Revised return cannot be dated before the original return"),
        (rev.filing_date > to_date(RULES["revised_return"]["last_date"]),
         f"Revised returns close on {in_words(RULES['revised_return']['last_date'])}: use compute_updated_return"),
        (rev.assessment_completed, "A return cannot be revised after the assessment is completed"),
    ]
    return eligibility_issues(t, rev.filing_date) + [message for failed, message in checks if failed]


def compute_revised_return(t: CommonFacts, rev: RevisedReturn) -> dict:
    """s.139(5): the corrected figures replace the original return."""
    issues = revised_return_issues(t, rev)
    if issues:
        return refused(issues)
    # s.115BAC(6)(ii): the old regime is opted for along with the return due by 31 July; VR 190.
    due = due_date(t)
    too_late = rev.original_regime == "new" and rev.filing_date > due and not old_regime_chosen_by_form(t, due)
    barred = {"old": f"The original return used the new regime, and the old regime cannot be opted for after {in_words(due)}"}
    result = both_regimes(t, rev.filing_date, barred if too_late else None, revised=True)
    for r in (result["new_regime"], result["old_regime"]):
        if r["usable"] and r["regime"] != rev.original_regime:
            r["warnings"].append("This changes the regime used in the original return. The law does not say whether a "
                                 "revised return can do that: confirm before filing")
        adjust_for_refund_received(r, rev.refund_received)
    return {**result, "return_type": "revised"}
