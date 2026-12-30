"""The full computation of an original or revised return: one regime, or both side by side."""
from datetime import date

from .act_differences import warn_portal_total
from .arrears import with_relief
from .basis import as_on_portal, on_portal, shown
from .common import RULES, round10, to_date
from .forms import form_of
from .interest import TaxPosition, interest_and_fee, warn_dividend
from .models import CommonFacts
from .prepare import prepared
from .years import official_name


def income_and_tax(t: CommonFacts, regime: str) -> tuple[dict, TaxPosition | None]:
    """One regime of the taxpayer's form, from income to net tax, and whether that regime can still be chosen. The lines are in whole
    rupees; the tax in the second part keeps its paise."""
    notes: list = []
    form = form_of(t)
    t = with_relief(prepared(t, notes), regime, form.income_and_tax, notes)
    result, position = form.income_and_tax(t, regime)
    result["warnings"] += notes
    if refusal := form.regime_refusal(t, regime, due_in(result), result["warnings"]):
        result["issues"].insert(0, refusal)
        result["usable"] = False
    return shown(result), position


def due_in(result: dict) -> date:
    return to_date(result.get("due_date", RULES["due_date"]))


def due_date(t: CommonFacts) -> date:
    """The last date for this taxpayer's return, and so for choosing the old regime."""
    return due_in(form_of(t).income_and_tax(t, "old")[0])


def compute_regime(t: CommonFacts, regime: str, refiled_on: date | None = None, revised: bool = False) -> dict:
    """By the Act, with a warning if the portal's total is another."""
    result = _compute_regime(t, regime, refiled_on, revised)
    if on_portal():
        return result
    with as_on_portal():
        warn_portal_total(t, result, _compute_regime(t, regime, refiled_on, revised))
    return result


def _compute_regime(t: CommonFacts, regime: str, refiled_on: date | None, revised: bool) -> dict:
    result, position = income_and_tax(t, regime)
    if position is None:
        return result
    charges = interest_and_fee(t, position, refiled_on, revised)
    warn_dividend(t, charges["interest_234C"], result["warnings"])
    liability = position.tax + sum(charges.values())
    advance = sum(p.amount for p in t.advance_tax)
    self_assessment = sum(p.amount for p in t.self_assessment_tax)
    balance = round10(liability - t.tds_tcs - advance - self_assessment)
    result.update({
        **charges, "total_liability": shown(liability),
        "tds_tcs": t.tds_tcs, "advance_tax": advance, "self_assessment_tax": self_assessment,
        "tax_payable": max(0, balance), "refund": max(0, -balance),
    })
    return result


def both_regimes(t: CommonFacts, refiled_on: date | None = None, barred: dict[str, str] | None = None, revised: bool = False) -> dict:
    """`refiled_on` is the date of this return if an earlier one was filed; `barred` gives the reason for each regime
    it cannot use."""
    new, old = (compute_regime(t, regime, refiled_on, revised) for regime in ("new", "old"))
    for r in (new, old):
        if r["regime"] in (barred or {}):
            r["issues"].append(barred[r["regime"]])
            r["usable"] = False
    usable = [r for r in (new, old) if r["usable"]]
    best = min(usable, key=lambda r: r["total_liability"])["regime"] if usable else None
    return {**official_name(), "eligible": bool(usable), "issues": [],
            "lower_tax_regime": best, "new_regime": new, "old_regime": old}


def adjust_for_refund_received(r: dict, received: int) -> None:
    """The return shows the full corrected refund; the department adjusts what it already paid."""
    if received and "refund" in r:
        net = r["tax_payable"] - r["refund"] + received
        r.update({"refund_already_received": received, "refund_to_pay_back": max(0, net), "further_refund": max(0, -net)})
        if net > 0:
            r["warnings"].append("Interest on the excess refund (s.234D) is not computed")


def refused(issues: list) -> dict:
    return {**official_name(), "eligible": False, "issues": issues}
