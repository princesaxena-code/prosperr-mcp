"""Revised return u/s 139(5)."""
from .common import RULES, to_date
from .eligibility import eligibility_issues
from .models import RevisedReturn, Taxpayer
from .regime import both_regimes, refused


def revised_return_issues(t: Taxpayer, rev: RevisedReturn) -> list[str]:
    checks = [
        (rev.filing_date < t.filing_date, "Revised return cannot be dated before the original return"),
        (rev.filing_date > to_date(RULES["revised_return"]["last_date"]),
         "Revised returns close on 31 Mar 2027: use compute_updated_return"),
        (rev.assessment_completed, "A return cannot be revised after the assessment is completed"),
    ]
    return eligibility_issues(t, rev.filing_date) + [message for failed, message in checks if failed]


def compute_revised_return(t: Taxpayer, rev: RevisedReturn) -> dict:
    """s.139(5): the corrected figures replace the original return."""
    issues = revised_return_issues(t, rev)
    if issues:
        return refused(issues)
    # s.115BAC(6)(ii): the old regime is opted for along with the return due by 31 July; VR 190.
    too_late = rev.original_regime == "new" and rev.filing_date > to_date(RULES["due_date"])
    result = both_regimes(t, rev.filing_date, "The original return used the new regime, and the old regime cannot be "
                                              "opted for after 31 Jul 2026" if too_late else None)
    for r in (result["new_regime"], result["old_regime"]):
        if r["usable"] and r["regime"] != rev.original_regime:
            r["warnings"].append("This changes the regime used in the original return. The law does not say whether a "
                                 "revised return can do that: confirm before filing")
        if rev.refund_received and "refund" in r:
            # The return shows the full corrected refund; the department adjusts what it already paid.
            net = r["tax_payable"] - r["refund"] + rev.refund_received
            r.update({"refund_already_received": rev.refund_received, "refund_to_pay_back": max(0, net),
                      "further_refund": max(0, -net)})
            if net > 0:
                r["warnings"].append("Interest on the excess refund (s.234D) is not computed")
    return {**result, "return_type": "revised"}
