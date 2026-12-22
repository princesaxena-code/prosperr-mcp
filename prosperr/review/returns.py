"""Facts about a revised, special or updated return that nobody gave."""
from collections.abc import Iterator

from ..models import RevisedReturn, SpecialReturn, UpdatedReturn
from .case import Ask, Case, not_given

BARS_TO_ITR_U = {
    "updated_return_already_filed": "an ITR-U was already filed for this year",
    "search_survey_or_seizure": "a tax search, survey or seizure",
    "assessment_pending_or_completed": "an assessment for the year pending or completed",
    "information_received_or_prosecution": "a notice about black money, benami property, money laundering or treaty information, or prosecution",
    "notice_148a_after_36_months": "a s.148A notice more than 36 months after the assessment year",
}


def questions(case: Case) -> Iterator[Ask]:
    d = case.details
    if isinstance(d, RevisedReturn):
        yield from _refund(d, "revised")
        if not_given(d, "assessment_completed"):
            yield Ask("assessment", "Has the department completed an assessment for the year? An intimation u/s 143(1) does not count.",
                      "After an assessment the return cannot be revised", ["revised.assessment_completed"])
    if isinstance(d, SpecialReturn) and d.earlier_regime:
        yield from _refund(d, "special")
    if isinstance(d, UpdatedReturn):
        if missing := not_given(d, *BARS_TO_ITR_U):
            yield Ask("itr_u_bars", "Yes or no for each: " + "; ".join(BARS_TO_ITR_U[m] for m in missing) + "?", "Any one of these bars an updated return",
                      [f"updated.{m}" for m in missing])
        if d.earlier_return:
            missing = not_given(d.earlier_return, "refund_claimed", "refund_received", "amount_left_unpaid", "interest_234b_234c_paid", "fees_paid")
            if missing:
                yield Ask("earlier_return", "From the earlier return: the refund claimed and received, any tax left unpaid, and the interest and late fee paid?",
                          "The tax now due is worked out from them", [f"updated.earlier_return.{m}" for m in missing])


def _refund(d, where: str) -> Iterator[Ask]:
    if not_given(d, "refund_received"):
        yield Ask("refund_received", "Has any refund already come in for this year?", "It has to be set against the new refund or paid back",
                  [f"{where}.refund_received"])
