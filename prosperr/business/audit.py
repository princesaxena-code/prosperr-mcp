"""Tax audit u/s 44AB, books u/s 44AA, and the due date that follows from them: s.139(1) Explanation 2."""
from datetime import date

from ..common import RULES, to_date
from .models import Business
from .presumptive import least_profit_44ada, within_limit_44ada

LESS_THAN_44AE = "Less profit than s.44AE presumes is claimed (s.44AB(c))"
TRADING = ("business", "speculation", "specified")


def turnover_of(businesses: list[Business]) -> tuple[int, int]:
    """(turnover of all businesses, receipts of all professions). Presumptive ones are not in `businesses`."""
    return sum(b.turnover for b in businesses if b.kind in TRADING), sum(b.turnover for b in businesses if b.kind == "profession")


def cash_share_needed(businesses: list[Business]) -> bool:
    """The turnover is between Rs 1 crore and Rs 10 crore, and nobody said how much of the receipts and payments was in cash."""
    r, (turnover, _) = RULES["audit"], turnover_of(businesses)
    return r["business"] < turnover <= r["business_little_cash"] and any(b.cash_over_5_percent is None for b in businesses if b.kind in TRADING)


def audit_reasons(t, regime: str) -> list[str]:
    """Why the accounts must be audited, whatever the income."""
    r, (turnover, receipts) = RULES["audit"], turnover_of(t.businesses)
    little_cash = not any(b.cash_over_5_percent for b in t.businesses if b.kind in TRADING)
    a = t.audit
    checks = [
        (turnover > r["business_little_cash" if little_cash else "business"], "Turnover is above the limit of s.44AB(a)"),
        (receipts > r["profession"], "Professional receipts are above Rs 50 lakh (s.44AB(b))"),
        (a.required_by_other_law, "Another law requires an audit"),
        (a.less_than_44ae and not RULES["presumptive"]["lower_profit_always_needs_audit"], LESS_THAN_44AE),
        (a.less_than_44bb, "Less profit than s.44BB presumes is claimed (s.44AB(c))"),
        (a.royalty_through_office_in_india, "Royalty or technical fees through an office in India (s.44DA(2))"),
        (regime == "old" and any(u.kind != "biodegradable_waste" and u.audit_report_filed for u in t.unit_profits), "A deduction for the profits of a unit is claimed (s.80-IA(7))"),
    ]
    return [message for applies, message in checks if applies]


def audit_reasons_if_taxable(t, profits: dict[int, int]) -> list[str]:
    """The same for reasons that count only if total income is above the basic exemption. `profits` has the taxable profit of each business, by its place."""
    reasons, individual = [], t.status == "individual" and t.is_resident
    if t.audit.left_44ad:
        reasons.append("s.44AD was left within five years (s.44AD(5))")
    professions = [(b, profits[i]) for i, b in enumerate(t.businesses) if b.named_profession]
    receipts = sum(b.turnover for b, _ in professions)
    # Cash is not known here, so the lower limit is enough: above it s.44AB(b) needs an audit anyway.
    if professions and individual and within_limit_44ada(receipts, receipts) and sum(p for _, p in professions) < least_profit_44ada(receipts):
        reasons.append("Less than half of the professional receipts is declared as profit (s.44ADA(4))")
    if RULES["presumptive"]["lower_profit_always_needs_audit"] and t.audit.less_than_44ae:
        reasons.append(LESS_THAN_44AE)
    p = t.presumptive
    not_eligible = professions or p.professions or p.earns_commission_or_brokerage or p.runs_an_agency
    if RULES["presumptive"]["lower_profit_always_needs_audit"] and t.is_resident and not not_eligible:
        r = RULES["presumptive"]["business"]
        trading = [(b, profits[i]) for i, b in enumerate(t.businesses) if b.kind in TRADING]
        turnover = sum(b.turnover for b, _ in trading)
        if trading and turnover <= r["turnover_limit"] and sum(p for _, p in trading) * 100 < turnover * r["percent_through_bank"]:
            reasons.append("The profit is less than s.58(2) of the new Act presumes for a small business (s.58(3) of the new Act)")
    return reasons


def due_date(t, audited: bool) -> date:
    firms, a = t.firms, t.audit
    if a.transfer_pricing_report or a.spouse_5a_firm_has_transfer_pricing_report or any(f.firm_has_transfer_pricing_report for f in firms):
        return to_date(RULES["due_date_transfer_pricing"])
    if audited or a.spouse_5a_firm_is_audited or any(f.firm_is_audited for f in firms):
        return to_date(RULES["due_date_audit"])
    return to_date(RULES["due_date_profession" if t.earns_business_income or firms else "due_date"])


def books_needed(t, income: int) -> bool:
    """s.44AA for an individual or family. The three years before are not known here, so this year's figures stand for them."""
    r, (turnover, receipts) = RULES["books"], turnover_of(t.businesses)
    return any(b.named_profession for b in t.businesses) or turnover + receipts > r["turnover"] or income > r["income"]
