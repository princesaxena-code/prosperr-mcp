"""One regime from income to net tax, and the full computation of an original or revised return."""
from datetime import date

from .common import RULES, round10, to_date
from .deductions import chapter_via_deductions
from .income import house_property_income, salary_income
from .interest import TaxPosition, interest_and_fee, warn_dividend
from .models import Taxpayer
from .tax import age_during_year, slabs_for, tax_on_income


def income_and_tax(t: Taxpayer, regime: str) -> tuple[dict, TaxPosition | None]:
    """Everything up to net tax: the lines to report, and the figures interest and fees need.
    The second part is None when income is too high for ITR-1."""
    rules, age = RULES[regime], age_during_year(t.date_of_birth)
    issues, warnings = [], []
    if regime == "old" and t.filing_date > to_date(RULES["due_date"]):
        issues.append("Old regime is not available in a belated return (it must be opted for by 31 Jul 2026)")

    salary = salary_income(t, regime, warnings)
    o = t.other_sources
    pension_deduction = min((o.family_pension + 1) // 3, rules["family_pension_cap"])
    other = o.savings_interest + o.deposit_interest + o.dividend + o.other + o.family_pension - pension_deduction

    house = house_property_income(t, regime)
    if house < 0:
        if regime == "new":
            warnings.append(f"House property loss of Rs {-house} cannot be set off in the new regime and is ignored")
            house = 0
        else:
            setoff = min(-house, RULES["house_property"]["loss_setoff_cap"], salary["income_from_salary"] + other)
            if setoff < -house:
                issues.append(f"House property loss of Rs {-house - setoff} must be carried forward: use ITR-2")
            house = -setoff

    ltcg = t.ltcg_112a
    normal_gti = salary["income_from_salary"] + house + other
    deductions = chapter_via_deductions(t, regime, age, normal_gti, warnings)
    # s.288A rounds the whole total income. The slab-rate part is rounded on its own, as the official utility does.
    taxable = round10(normal_gti - deductions["total_allowed"])
    total_income = round10(normal_gti + ltcg - deductions["total_allowed"])
    too_high = taxable > RULES["itr1_income_limit"]  # rule 117: the limit excludes LTCG
    if too_high:
        issues.append("Total income is above Rs 50 lakh: use ITR-2 (surcharge is not computed here)")

    result = {
        "regime": regime, "usable": not issues, "issues": issues, "warnings": warnings,
        "salary": salary, "income_from_house_property": house,
        "other_sources": {"family_pension_deduction": pension_deduction, "income_from_other_sources": other},
        "ltcg_112a_tax_free": ltcg, "gross_total_income": normal_gti + ltcg,
        "deductions_chapter_via": deductions, "total_income": total_income,
        "income_taxed_at_slab_rates": taxable,
    }
    if too_high:
        return result, None

    slab, rebate, cess = tax_on_income(taxable, total_income, regime, age)
    after_rebate = slab - rebate
    relief = min(t.relief_section_89, after_rebate + cess)
    if relief and not (salary["gross_salary"] or o.family_pension):
        warnings.append("Section 89 relief not allowed: there is no salary or family pension")
        relief = 0
    tax = after_rebate + cess - relief

    def tax_without(amount: int) -> int:
        s, rb, c = tax_on_income(max(0, taxable - amount), max(0, total_income - amount), regime, age)
        return max(0, s - rb + c - relief)

    result.update({"tax_at_slab_rates": slab, "rebate_87A": rebate, "tax_after_rebate": after_rebate, "cess": cess,
                   "relief_89": relief, "net_tax": tax})
    return result, TaxPosition(tax=tax, tax_without=tax_without, age=age, total_income=total_income,
                               gti=normal_gti + ltcg, exemption=slabs_for(regime, age)[0][0])


def compute_regime(t: Taxpayer, regime: str, refiled_on: date | None = None, revised: bool = False) -> dict:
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
        **charges, "total_liability": liability,
        "tds_tcs": t.tds_tcs, "advance_tax": advance, "self_assessment_tax": self_assessment,
        "tax_payable": max(0, balance), "refund": max(0, -balance),
    })
    return result


def both_regimes(t: Taxpayer, refiled_on: date | None = None, barred: dict[str, str] | None = None, revised: bool = False) -> dict:
    """`refiled_on` is the date of this return if an earlier one was filed; `barred` gives the reason for each regime
    it cannot use."""
    new, old = (compute_regime(t, regime, refiled_on, revised) for regime in ("new", "old"))
    for r in (new, old):
        if r["regime"] in (barred or {}):
            r["issues"].append(barred[r["regime"]])
            r["usable"] = False
    usable = [r for r in (new, old) if r["usable"]]
    best = min(usable, key=lambda r: r["total_liability"])["regime"] if usable else None
    return {"assessment_year": RULES["assessment_year"], "eligible": bool(usable), "issues": [],
            "lower_tax_regime": best, "new_regime": new, "old_regime": old}


def adjust_for_refund_received(r: dict, received: int) -> None:
    """The return shows the full corrected refund; the department adjusts what it already paid."""
    if received and "refund" in r:
        net = r["tax_payable"] - r["refund"] + received
        r.update({"refund_already_received": received, "refund_to_pay_back": max(0, net), "further_refund": max(0, -net)})
        if net > 0:
            r["warnings"].append("Interest on the excess refund (s.234D) is not computed")


def refused(issues: list) -> dict:
    return {"assessment_year": RULES["assessment_year"], "eligible": False, "issues": issues}
