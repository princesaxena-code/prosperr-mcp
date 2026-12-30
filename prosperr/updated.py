"""Updated return (ITR-U) u/s 139(8A), with tax u/s 140B."""
from .act_differences import warn_portal_total
from .basis import as_on_portal, percent_of, shown
from .common import RULES, in_words, month_number, one_percent, round10, to_date
from .eligibility import eligibility_issues
from .forms import regime_without_a_return
from .interest import TaxPosition, instalment_interest, interest_and_fee, must_pay_advance_tax, warn_dividend
from .models import CommonFacts, EarlierReturn, UpdatedReturn
from .regime import income_and_tax, refused
from .years import official_name


def updated_return_issues(t: CommonFacts, upd: UpdatedReturn) -> list[str]:
    rules, e = RULES["updated_return"], upd.earlier_return
    checks = [
        (upd.filing_date > to_date(rules["additional_tax"][-1][0]), f"Updated returns close on {in_words(rules['additional_tax'][-1][0])}"),
        (upd.updated_return_already_filed, "Only one updated return is allowed for a year"),
        (upd.search_survey_or_seizure, "Updated return is barred after a search, survey or seizure"),
        (upd.assessment_pending_or_completed, "Updated return is barred: assessment is pending or completed"),
        (upd.information_received_or_prosecution, "Updated return is barred: information was received under a specified law or treaty, or prosecution has started"),
        (upd.notice_148a_after_36_months, "Updated return is barred: s.148A notice issued after 36 months"),
        (upd.notice_148_reply_by is not None and upd.filing_date > upd.notice_148_reply_by,
         "The time allowed in the s.148 notice has passed"),
    ]
    if e is None:
        checks += [
            (upd.filing_date < to_date(rules["opens_if_no_return_filed"]),
             f"A belated return can still be filed until {in_words(RULES['belated_last_date'])}, without additional tax"),
            (t.filing_date != upd.filing_date, "With no earlier return, both filing dates must be the date of the updated return"),
            (bool(t.self_assessment_tax), "With no earlier return, self-assessment tax already paid cannot be credited here: work it out by hand"),
        ]
    else:
        checks += [
            (upd.filing_date < to_date(rules["opens_if_return_filed"]),
             f"A revised return is possible until {in_words(RULES['revised_return']['last_date'])} without additional tax: use compute_revised_return"),
            (e.filing_date < t.filing_date, "The last valid return cannot be dated before the original return"),
            (e.filing_date > to_date(RULES["revised_return"]["last_date"]), f"The last valid return must be dated by {in_words(RULES['revised_return']['last_date'])}"),
            (_self_assessment_split(t, upd) < 0,
             "Interest and fees paid with the earlier return are more than its self-assessment tax: check the figures"),
        ]
    return (eligibility_issues(t, e.filing_date if e else None, late_first_return_allowed=e is None)
            + [message for failed, message in checks if failed])


def compute_updated_return(t: CommonFacts, upd: UpdatedReturn) -> dict:
    """s.139(8A) with tax u/s 140B. The regime is that of the earlier return, or the new regime
    if none was filed: the old regime can be opted for only by the due date. With business income, a Form 10-IEA of an earlier year goes on."""
    result = _compute(t, upd)
    if result["eligible"]:
        with as_on_portal():
            portal = _compute(t, upd)
        warn_portal_total(t, result["computation"], portal.get("computation", {}))
    return result


def _compute(t: CommonFacts, upd: UpdatedReturn) -> dict:
    issues, e = updated_return_issues(t, upd), upd.earlier_return
    if issues:
        return refused(issues)
    result, position = income_and_tax(t, e.regime if e else regime_without_a_return(t))
    if position is None or not result["usable"]:
        return {**refused(result["issues"]), "computation": result}

    if e:
        lines = _updated_after_earlier_return(t, upd, position, result["warnings"])
        if t.relief_section_89 or t.late_salary:
            result["warnings"].append("Relief u/s 89 is allowed only if it was claimed in the earlier return")
    else:
        lines = interest_and_fee(t, position)
        lines["tax_due"] = position.tax - t.tds_tcs - sum(p.amount for p in t.advance_tax)
        lines["interest_due"] = lines["interest_234A"] + lines["interest_234B"] + lines["interest_234C"]
    warn_dividend(t, lines["interest_234C"], result["warnings"])

    more_loss, smaller = _change_in_losses(e, result)
    if e and shown(position.tax) < e.net_tax:
        issues.append("Updated return cannot reduce the tax liability")
    if more_loss and not position.total_income:
        issues.append("Updated return cannot be a return of a loss, unless it reduces the loss of a return filed on time")
    elif more_loss:
        result["warnings"].append("More loss is carried forward than in the earlier return. An updated return is meant for more income or "
                                  "less loss: check the figures")
    if smaller:
        result["warnings"].append("The loss or credit carried forward becomes smaller: an updated return is also needed for each later "
                                  "year that used it (s.139(8A), seventh proviso)")
    if round10(lines["tax_due"]) < 0:
        issues.append("An updated return cannot claim or increase a refund")
    elif not round10(lines["tax_due"]) and not smaller:
        result["warnings"].append("There is no tax to pay with this updated return. s.139(8A) does not forbid it, but the portal may not accept it")
    result.update({"usable": not issues, **shown(lines)})
    if issues:
        return {**refused(issues), "computation": result}

    # Additional tax is on tax and interest, not on the fee.
    percent, aggregate = _additional_tax_percent(upd), max(0, lines["tax_due"] + lines["interest_due"])
    additional = percent_of(aggregate, percent)
    result.update({"tds_tcs": t.tds_tcs, "tax_and_interest_due": shown(aggregate), "additional_tax_percent": percent,
                   "additional_tax": shown(additional), "total_payable": round10(aggregate + lines["fee_234F"] + additional)})
    return {**official_name(), "return_type": "updated", "eligible": True, "issues": [],
            "computation": result}


def _change_in_losses(e: EarlierReturn | None, result: dict) -> tuple[bool, bool]:
    """(more loss than in the earlier return, less loss or minimum tax credit): s.139(8A), sixth and seventh provisos. ITR-2 only."""
    if not e:
        return False, False
    losses = sum(result.get("losses_carried_forward", {}).values())
    return losses > e.losses_carried_forward, (losses < e.losses_carried_forward
                                               or result.get("minimum_tax_credit_earned", 0) < e.minimum_tax_credit)


def _updated_after_earlier_return(t: CommonFacts, upd: UpdatedReturn, position: TaxPosition, warnings: list) -> dict:
    """s.140B(2) and (4). Credits are those of the earlier return, and any refund on it is added
    back. No 234A or 234F: neither applies once a return has been filed."""
    e = upd.earlier_return
    assessed = max(0, position.tax - t.tds_tcs)
    advance = sum(p.amount for p in t.advance_tax)
    tax_paid = advance + _self_assessment_split(t, upd) + e.regular_assessment_tax_paid
    refund = e.refund_received or e.refund_claimed

    i234b = i234c = 0
    if must_pay_advance_tax(position, assessed):
        i234c = instalment_interest(t, position)
        if advance * 100 < (assessed + e.refund_received) * 90:
            months = month_number(upd.filing_date) - month_number(to_date(RULES["fy_end"]))
            i234b = one_percent(assessed + e.refund_received - tax_paid) * months
    if e.refund_claimed and not e.refund_received:
        warnings.append("The refund claimed earlier is added back as Form ITR-U requires, on the footing that it will still be paid")
    if e.amount_left_unpaid:
        warnings.append("Tax left unpaid on the earlier return is not included here and must be paid separately")
    return {"interest_234A": 0, "interest_234B": i234b, "interest_234C": i234c, "fee_234F": 0,
            "interest_already_paid": e.interest_234b_234c_paid, "refund_added_back": refund,
            "tax_due": position.tax - t.tds_tcs - tax_paid + refund - e.amount_left_unpaid,
            "interest_due": max(0, i234b + i234c - e.interest_234b_234c_paid)}


def _self_assessment_split(t: CommonFacts, upd: UpdatedReturn) -> int:
    """Tax part of the self-assessment challans claimed in the earlier return."""
    e = upd.earlier_return
    return sum(p.amount for p in t.self_assessment_tax) - e.interest_234a_paid - e.interest_234b_234c_paid - e.fees_paid


def _additional_tax_percent(upd: UpdatedReturn) -> int:
    rules = RULES["updated_return"]
    percent = next(p for last, p in rules["additional_tax"] if upd.filing_date <= to_date(last))
    return percent + (rules["notice_148_extra_percent"] if upd.notice_148_reply_by else 0)
