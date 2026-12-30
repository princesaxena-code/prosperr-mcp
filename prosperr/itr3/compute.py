"""ITR-3: who can use it here, and one regime from income to net tax. The computation is ITR-2's, with business income as one more head."""
from ..business.audit import audit_reasons, audit_reasons_if_taxable, books_needed, cash_share_needed, due_date, turnover_of
from ..business.presumptive import least_profit_44ad, least_profit_44ada, presumptive_issues
from ..business.profit import Filing
from ..basis import percent_of
from ..common import RULES, in_words, round10
from ..interest import TaxPosition
from ..itr2 import compute as itr2
from ..itr2.business_losses import BUSINESS_POOLS
from ..itr4 import must_file_for_receipts
from .models import Itr3Taxpayer


def itr3_issues(t: Itr3Taxpayer) -> list[str]:
    earlier = t.depreciation_brought_forward or t.specified_losses_brought_forward or any(x.business or x.speculation for x in t.losses_brought_forward)
    a = t.audit
    needs_it = (t.earns_business_income or t.firms or earlier or a.transfer_pricing_report or t.spouse_income_5a)
    office_abroad = any(b.head_office_expenses for b in t.businesses) and t.is_resident
    checks = [
        (not needs_it, "No business or professional income, no firm and no earlier business loss: use ITR-1 or ITR-2"),  # VR 303
        (bool(t.non_resident_businesses) and t.is_resident, "s.44B to 44BBD are for non-residents only: enter the business in businesses"),
        (cash_share_needed(t.businesses), "Turnover is above Rs 1 crore: say in cash_over_5_percent whether more than 5% of all receipts, or of all payments, were in cash. "
         "It decides the audit and the due date"),
        (office_abroad, "head_office_expenses are for a non-resident only (s.44C)"),
        (t.royalty_in_business_income > 0 and not t.businesses, "royalty_in_business_income needs the profession in businesses"),
    ]
    d = t.deductions
    claims_part_c = bool(t.sez_units or t.unit_profits or t.new_employees or d.section_80qqb or d.section_80rrb)
    return ([message for failed, message in checks if failed] + itr2.shared_issues(t)
            + presumptive_issues(t.presumptive, t.status, t.is_resident, claims_part_c))


def income_and_tax(t: Itr3Taxpayer, regime: str) -> tuple[dict, TaxPosition]:
    """Some reasons for an audit count only if total income is above the exemption limit, and the audit moves the due date, which decides what was
    paid in time. So the year is worked out without them first, and again if they apply."""
    reasons = audit_reasons(t, regime)
    result, position = itr2.income_and_tax(t, regime, Filing(due_date(t, bool(reasons)), bool(reasons)))
    if not reasons:
        extra = audit_reasons_if_taxable(t, result["business"].pop("taxable_profits"))
        if extra and result["total_income"] > position.exemption:
            reasons = extra
            result, position = itr2.income_and_tax(t, regime, Filing(due_date(t, True), True))
        elif extra and RULES["presumptive"]["lower_profit_always_needs_audit"]:
            result["warnings"].append("The profit is lower than the presumed profit. Total income is not above the basic exemption, so s.58(3) of the new Act asks for no audit, "
                                      "but the table in s.63(1) of the new Act names no income limit. Confirm with a tax professional")
    result["business"].pop("taxable_profits", None)
    due = due_date(t, bool(reasons))
    result |= {"due_date": due.isoformat(), "audit_needed": reasons}
    _advise(t, result, reasons)
    turnover, receipts = turnover_of(t.businesses)
    p = t.presumptive
    turnover, receipts = turnover + sum(b.turnover for b in p.businesses), receipts + sum(x.receipts for x in p.professions)
    return result, position._replace(
        due=due, business_income=t.earns_business_income, one_instalment=bool(p.businesses or p.professions),
        must_file=position.must_file or must_file_for_receipts(turnover, receipts))


def tax_on_money_kept_abroad(amount: int) -> int:
    """s.92CE(2A): a final tax of its own. It is not income-tax on the year's income, so no TDS, credit or advance tax goes against it."""
    r = RULES["money_kept_abroad"]
    tax = percent_of(amount, r["percent"])
    tax += percent_of(tax, r["surcharge_percent"])
    return round10(tax + percent_of(tax, RULES["cess_percent"]))


def _presumptive_instead(t: Itr3Taxpayer, result: dict) -> str | None:
    """The section that would do away with the audit, if the one business or profession could use it with the same profit."""
    if len(t.businesses) != 1 or not t.is_resident or t.presumptive.businesses or t.presumptive.professions:
        return None
    b, profit = t.businesses[0], result["business"]["businesses"][0]["profit"]
    if b.kind == "business" and b.turnover <= RULES["presumptive"]["business"]["turnover_limit"] and profit >= least_profit_44ad(b.turnover, 0):
        return "s.44AD"
    if b.named_profession and t.status == "individual" and b.turnover <= RULES["presumptive"]["profession"]["receipts_limit_little_cash"] and profit >= least_profit_44ada(b.turnover):
        return "s.44ADA (if not more than 5% was received in cash)"
    return None


def _advise(t: Itr3Taxpayer, result: dict, reasons: list[str]) -> None:
    warnings, forms = result["warnings"], result["schedules_to_fill"]
    if reasons:
        warnings.append(f"The accounts must be audited, with the report by {in_words(RULES['audit_report_by'])}: {'; '.join(reasons)}. A late one costs "
                        f"{RULES['late_audit_costs']} (s.271B)")
        forms.append("Form 3CA or 3CB with 3CD: audit report")
    if RULES["losses"]["depreciation_against_other_heads_is_doubtful"] and any(
            set(result["losses_set_off_against"].get(kind, {})) - set(BUSINESS_POOLS) for kind in ("this_years_depreciation", "earlier_depreciation")):
        warnings.append("Depreciation was set off against income other than business income. s.33(11) of the new Act allows it up to the profits and gains chargeable for the year. "
                        "The 1961 Act had nearly the same words and allowed this, but they can be read as business profits only: confirm with a tax professional")
    if reasons and (scheme := _presumptive_instead(t, result)):
        warnings.append(f"The profit is not below what {scheme} presumes. If it is declared under that section, no audit is needed for the turnover (s.44AB). "
                        "Enter it in presumptive to do so. The due date is then earlier")
    if t.businesses and books_needed(t, result["business"]["income_after_losses"]):
        warnings.append("Books of account must be kept (s.44AA). Without them the penalty can be Rs 25,000 (s.271A)")
    if t.money_kept_abroad:
        result["tax_on_money_kept_abroad"] = tax = tax_on_money_kept_abroad(t.money_kept_abroad)
        warnings.append(f"Rs {tax:,} of tax on the money kept abroad must be paid by a challan of its own (s.92CE(2A)). It is not in the net tax here, and no credit is given for it")
        forms.append("Schedule TPSA: tax on money not brought back after a transfer price adjustment")
    if t.audit.royalty_through_office_in_india:
        forms.append("Form 3CE: audit report for royalty or technical fees")
    if t.audit.transfer_pricing_report:
        forms.append("Form 3CEB: report on transactions with related parties")
    if result["minimum_tax"]["tax"]:
        forms.append("Form 29C: accountant's report on minimum tax")
    if result["deductions_chapter_via"].get("10AA"):
        forms.append("Form 56F for section 10AA")
    if any(name.startswith(("80-I", "80LA")) for name in result["deductions_chapter_via"]):
        forms.append("Form 10CCB, or the report of s.80LA, for the profits of units")
    if result["deductions_chapter_via"].get("80JJAA"):
        forms.append("Form 10DA for section 80JJAA")
    if t.firms:
        forms.append("Schedule IF: firms in which the taxpayer is a partner")
