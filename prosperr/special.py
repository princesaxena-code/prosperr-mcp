"""Returns filed in reply to a notice (s.142(1), s.148, s.139(9)) or late with permission (s.119(2)(b))."""
from .common import RULES, in_words, to_date
from .eligibility import eligibility_issues
from .forms import old_regime_chosen_by_form
from .models import CommonFacts, SpecialReturn
from .regime import adjust_for_refund_received, both_regimes, due_date, refused

TIME_PASSED = {
    "142(1)": "The time allowed in the s.142(1) notice has passed: the officer can assess by best judgment (s.144). Ask for more time",
    "148": "The time allowed in the s.148 notice has passed: a return filed now does not count as a return (s.148(2))",
    "139(9)": "The time allowed to correct the defect has passed: the return is treated as never filed unless the officer condones the delay",
    "119(2)(b)": "The time allowed in the order has passed",
}


def special_return_issues(t: CommonFacts, s: SpecialReturn) -> list[str]:
    due, belated_last = due_date(t), to_date(RULES["belated_last_date"])
    earlier, noticed = s.earlier_regime is not None, s.notice_or_order_date
    checks = [
        (s.filing_date < noticed, "This return cannot be dated before the notice or order"),
        (s.reply_by is not None and s.filing_date > s.reply_by, TIME_PASSED[s.filed_under]),
        (earlier and noticed < t.filing_date, "The notice cannot be dated before the earlier return"),
        (not earlier and t.filing_date != s.filing_date, "With no earlier return, both filing dates must be the date of this return"),
        (s.filed_under == "142(1)" and noticed <= due, f"A s.142(1) notice can ask for a return only after {in_words(due)}"),
        (s.filed_under == "119(2)(b)" and s.filing_date <= belated_last,
         f"No permission is needed until {in_words(belated_last)}: file a belated return instead"),
    ]
    return (eligibility_issues(t, s.filing_date, late_first_return_allowed=not earlier)
            + [message for failed, message in checks if failed])


def compute_special_return(t: CommonFacts, s: SpecialReturn) -> dict:
    """The whole year is computed again. With an earlier return, late interest and the late fee go by its
    date (s.234A, 234F) and s.234B runs up to this one. The s.234-I fee is only for s.139(5) returns."""
    issues = special_return_issues(t, s)
    if issues:
        return refused(issues)
    result = both_regimes(t, s.filing_date, _barred_regimes(t, s))
    for r in (result["new_regime"], result["old_regime"]):
        adjust_for_refund_received(r, s.refund_received)
        if "net_tax" in r:
            r["warnings"] += _warnings(s, r)
    return {**result, "return_type": s.filed_under}


def _barred_regimes(t: CommonFacts, s: SpecialReturn) -> dict[str, str]:
    if s.filed_under == "139(9)":
        other = "old" if s.earlier_regime == "new" else "new"
        return {other: "A corrected return must use the same regime as the defective return (VR 219)"}
    if s.filed_under == "148" and s.earlier_regime == "new" and not old_regime_chosen_by_form(t, due_date(t)):
        return {"old": f"The earlier return used the new regime, and the old regime cannot be opted for after {in_words(due_date(t))}"}
    return {}


def _warnings(s: SpecialReturn, r: dict) -> list[str]:
    out = []
    if s.filed_under in ("142(1)", "148"):
        out.append("This return cannot be followed by a revised or belated return: check every figure before filing")
    if s.filed_under == "148" and s.earlier_regime and r["regime"] != s.earlier_regime:
        out.append("This changes the regime used in the earlier return. The law does not say whether a s.148 return can do "
                   "that: confirm before filing")
    if s.filed_under == "119(2)(b)":
        if r["refund"]:
            out.append("No interest is paid on a refund claimed late with permission (CBDT Circular 11/2024)")
        else:
            out.append("There is no refund here. Permission is given for refund or loss claims (CBDT Circular 11/2024), so check "
                       "that the order covers this return; otherwise use compute_updated_return")
        if r["fee_234F"]:
            out.append("The s.234F late fee is included because the Act does not exempt a return filed with permission. Check the order")
    return out
