"""ITR-1 computation for AY 2026-27. Pure functions: no I/O apart from the rules file."""
import json
from datetime import date
from pathlib import Path

from .models import Taxpayer

RULES = json.loads((Path(__file__).parent / "rules" / "ay_2026_27.json").read_text())


def pct(amount: int, percent: int) -> int:
    """Percentage of a non-negative amount, to the nearest rupee (half up)."""
    return (amount * percent + 50) // 100


def round10(amount: int) -> int:
    """s.288A / 288B: nearest Rs 10, with 5 rounded up."""
    return (abs(amount) + 5) // 10 * 10 * (1 if amount >= 0 else -1)


def _d(text: str) -> date:
    return date.fromisoformat(text)


def age_during_year(dob: date) -> int:
    """Highest age reached in the year. A birthday on 1 April counts as reached on
    31 March (CBDT Circular 28/2016)."""
    end = _d(RULES["fy_end"])
    age = end.year - dob.year - ((dob.month, dob.day) > (end.month, end.day))
    return age + (1 if (dob.month, dob.day) == (4, 1) else 0)


def slab_tax(income: int, slabs: list) -> int:
    paise, lower = 0, 0
    for upper, rate in slabs:
        top = income if upper is None else min(income, upper)
        if top > lower:
            paise += (top - lower) * rate
        if upper is None or income <= upper:
            break
        lower = upper
    return (paise + 50) // 100


def eligibility_issues(t: Taxpayer) -> list[str]:
    checks = [
        (not t.resident_ordinarily, "Not resident and ordinarily resident: use ITR-2"),
        (t.has_capital_gains, "Capital gains are not supported yet (ITR-1 allows only LTCG u/s 112A up to Rs 1.25 lakh; otherwise ITR-2)"),
        (t.has_business_income, "Business or professional income: use ITR-3 or ITR-4"),
        (t.has_foreign_assets_or_income, "Foreign assets or income: use ITR-2"),
        (t.is_company_director, "Company director: use ITR-2"),
        (t.held_unlisted_shares, "Held unlisted equity shares: use ITR-2"),
        (t.has_brought_forward_loss, "Brought-forward loss: use ITR-2"),
        (t.has_lottery_or_other_special_rate_income, "Special-rate income such as lottery: use ITR-2"),
        (t.has_tds_194n_or_deferred_esop_tax, "TDS u/s 194N or deferred ESOP tax: use ITR-2"),
        (len(t.house_properties) > 2, "More than two house properties: use ITR-2"),
        (t.agricultural_income > 5000, "Agricultural income above Rs 5,000: use ITR-2"),
        (t.filing_date > _d(RULES["belated_last_date"]), "Filing after 31 Dec 2026 needs an updated return (ITR-U), which is not supported"),
        (t.filing_date <= _d(RULES["fy_end"]), "Filing date must be after 31 Mar 2026"),
        (any(not _d(RULES["fy_start"]) <= p.paid_on <= _d(RULES["fy_end"]) for p in t.advance_tax),
         "Advance tax dates must fall between 1 Apr 2025 and 31 Mar 2026"),
        (any(not _d(RULES["fy_end"]) < p.paid_on <= t.filing_date for p in t.self_assessment_tax),
         "Self-assessment tax dates must be after 31 Mar 2026 and not after the filing date"),
    ]
    return [message for failed, message in checks if failed]


def _salary(t: Taxpayer, regime: str) -> dict:
    old = regime == "old"
    gross = sum(s.gross_salary for s in t.salaries)
    exempt = sum(s.exempt_allowances_both_regimes + (s.exempt_allowances_old_regime_only if old else 0) for s in t.salaries)
    net = max(0, gross - exempt)
    standard = min(RULES[regime]["standard_deduction"], net)
    professional = min(sum(s.professional_tax for s in t.salaries), net - standard) if old else 0
    return {"gross_salary": gross, "exempt_allowances": exempt, "standard_deduction": standard,
            "professional_tax": professional, "income_from_salary": net - standard - professional}


def _house_property(t: Taxpayer, regime: str) -> int:
    """Net income (or loss) under the head, before set-off against other heads."""
    r = RULES["house_property"]
    let_out, normal_interest, restricted_interest = 0, 0, 0
    for h in t.house_properties:
        if h.kind == "self_occupied":
            if h.repairs_or_pre_1999_loan:
                restricted_interest += h.loan_interest
            else:
                normal_interest += h.loan_interest
        else:
            annual_value = max(0, h.annual_rent - h.municipal_taxes_paid)
            let_out += annual_value - pct(annual_value, r["standard_deduction_percent"]) - h.loan_interest
    if regime == "new":  # no s.24(b) interest on self-occupied property
        return let_out
    restricted = min(restricted_interest, r["self_occupied_interest_cap_repairs_or_old_loan"])
    return let_out - min(normal_interest + restricted, r["self_occupied_interest_cap"])


def _deductions(t: Taxpayer, regime: str, age: int, gti: int) -> dict:
    d, r = t.deductions, RULES["deductions"]
    basic = sum(s.basic_plus_da for s in t.salaries)
    out = {"80CCD(2)": 0, "80CCH": d.section_80cch}
    for s in t.salaries:
        rate = RULES[regime]["employer_nps_percent"]
        if regime == "old" and s.government_employer:
            rate = RULES["old"]["employer_nps_percent_government"]
        out["80CCD(2)"] += min(s.employer_nps_80ccd2, pct(s.basic_plus_da, rate))
    if regime == "old":
        nps = min(d.section_80ccd1, pct(basic, r["80ccd1_percent_of_salary"]))
        out["80C/80CCC/80CCD(1)"] = min(d.section_80c + nps, r["80c_group_cap"])
        out["80CCD(1B)"] = min(d.section_80ccd1b, r["80ccd1b_cap"])
        own_cap = r["80d_cap_senior"] if age >= 60 or d.self_family_has_senior else r["80d_cap"]
        parent_cap = r["80d_cap_senior"] if d.parents_senior else r["80d_cap"]
        out["80D"] = min(d.section_80d_self_family, own_cap) + min(d.section_80d_parents, parent_cap)
        out["80E"] = d.section_80e
        o = t.other_sources
        if age >= 60:
            out["80TTB"] = min(o.savings_interest + o.deposit_interest, r["80ttb_cap"])
        else:
            out["80TTA"] = min(o.savings_interest, r["80tta_cap"])
        out.update(d.other_eligible_old_regime)
    out = {k: v for k, v in out.items() if v}
    out["total_allowed"] = min(sum(out.values()), gti)
    return out


def _interest_and_fee(t: Taxpayer, tax: int, age: int, total_income: int, gti: int, exemption: int) -> dict:
    """Interest u/s 234A/B/C (1% simple, Rule 119A rounding) and the 234F fee."""
    a = RULES["advance_tax"]
    due = _d(RULES["due_date"])
    late = t.filing_date > due
    fee = 0
    if late and gti > exemption:
        f = RULES["late_fee"]
        fee = f["up_to_limit"] if total_income <= f["income_limit"] else f["above_limit"]

    assessed = max(0, tax - t.tds_tcs)
    advance = sum(p.amount for p in t.advance_tax)
    # Resident seniors without business income need not pay advance tax (s.207).
    liable = age < 60 and assessed >= a["threshold"]
    charge_b = liable and advance * 100 < assessed * 90
    shortfall = max(0, assessed - advance)

    def one_percent(base: int) -> int:
        return max(0, base) // 100

    i234c = 0
    if liable:
        for q in a["instalments"]:
            paid = sum(p.amount for p in t.advance_tax if p.paid_on <= _d(q["pay_by"]))
            if paid * 100 < assessed * q["safe_percent"]:
                i234c += one_percent(assessed * q["required_percent"] // 100 - paid) * q["months"]

    # Walk month by month from April 2026. A self-assessment payment first clears the
    # fee and interest due so far, then reduces the tax on which later interest runs.
    i234a = i234b = applied = to_principal = principal_by_due = 0
    payments = sorted(t.self_assessment_tax, key=lambda p: p.paid_on)
    for month in range(4, t.filing_date.month + 1):
        if charge_b:
            i234b += one_percent(shortfall - to_principal)
        if month > due.month:
            i234a += one_percent(shortfall - principal_by_due)
        for p in (p for p in payments if p.paid_on.month == month):
            fee_due = fee if p.paid_on > due else 0
            charges = max(0, fee_due + i234a + i234b + i234c - applied)
            to_charges = min(p.amount, charges)
            applied += to_charges
            to_principal += p.amount - to_charges
            if p.paid_on <= due:
                principal_by_due = to_principal
    return {"interest_234A": i234a, "interest_234B": i234b, "interest_234C": i234c, "fee_234F": fee}


def compute_regime(t: Taxpayer, regime: str) -> dict:
    rules, age = RULES[regime], age_during_year(t.date_of_birth)
    issues, warnings = [], []
    if regime == "old" and t.filing_date > _d(RULES["due_date"]):
        issues.append("Old regime is not available in a belated return (it must be opted for by 31 Jul 2026)")

    salary = _salary(t, regime)
    o = t.other_sources
    pension_deduction = min(o.family_pension // 3, rules["family_pension_cap"])
    other = o.savings_interest + o.deposit_interest + o.dividend + o.other + o.family_pension - pension_deduction

    house = _house_property(t, regime)
    if house < 0:
        if regime == "new":
            warnings.append(f"House property loss of Rs {-house} cannot be set off in the new regime and is ignored")
            house = 0
        else:
            setoff = min(-house, RULES["house_property"]["loss_setoff_cap"], salary["income_from_salary"] + other)
            if setoff < -house:
                issues.append(f"House property loss of Rs {-house - setoff} must be carried forward: use ITR-2")
            house = -setoff

    gti = salary["income_from_salary"] + house + other
    deductions = _deductions(t, regime, age, gti)
    total_income = round10(gti - deductions["total_allowed"])
    if total_income > RULES["itr1_income_limit"]:
        issues.append("Total income is above Rs 50 lakh: use ITR-2 (surcharge is not computed here)")

    result = {
        "regime": regime, "usable": not issues, "issues": issues, "warnings": warnings,
        "salary": salary, "income_from_house_property": house,
        "other_sources": {"family_pension_deduction": pension_deduction, "income_from_other_sources": other},
        "gross_total_income": gti, "deductions_chapter_via": deductions, "total_income": total_income,
    }
    if total_income > RULES["itr1_income_limit"]:
        return result

    if regime == "new":
        slabs = rules["slabs"]
    else:
        slabs = rules["slabs_80_plus" if age >= 80 else "slabs_60_to_79" if age >= 60 else "slabs_below_60"]
    slab = slab_tax(total_income, slabs)
    rebate, limit = 0, rules["rebate_income_limit"]
    if total_income <= limit:
        rebate = min(slab, rules["rebate_max"])
    elif rules["rebate_marginal_relief"]:
        rebate = max(0, slab - (total_income - limit))
    after_rebate = slab - rebate
    cess = pct(after_rebate, RULES["cess_percent"])
    relief = min(t.relief_section_89, after_rebate + cess)
    tax = after_rebate + cess - relief

    charges = _interest_and_fee(t, tax, age, total_income, gti, slabs[0][0])
    if charges["interest_234C"] and o.dividend:
        warnings.append("234C may be overstated: relief for dividend received after an instalment date is not modelled")
    liability = tax + sum(charges.values())
    advance = sum(p.amount for p in t.advance_tax)
    self_assessment = sum(p.amount for p in t.self_assessment_tax)
    balance = round10(liability - t.tds_tcs - advance - self_assessment)
    result.update({
        "tax_at_slab_rates": slab, "rebate_87A": rebate, "tax_after_rebate": after_rebate, "cess": cess,
        "relief_89": relief, "net_tax": tax, **charges, "total_liability": liability,
        "tds_tcs": t.tds_tcs, "advance_tax": advance, "self_assessment_tax": self_assessment,
        "tax_payable": max(0, balance), "refund": max(0, -balance),
    })
    return result


def compute_itr1(t: Taxpayer) -> dict:
    issues = eligibility_issues(t)
    if issues:
        return {"assessment_year": RULES["assessment_year"], "eligible": False, "issues": issues}
    new, old = compute_regime(t, "new"), compute_regime(t, "old")
    usable = [r for r in (new, old) if r["usable"]]
    best = min(usable, key=lambda r: r["total_liability"])["regime"] if usable else None
    return {"assessment_year": RULES["assessment_year"], "eligible": bool(usable), "issues": [],
            "lower_tax_regime": best, "new_regime": new, "old_regime": old}


COMPARABLE = ("income_from_salary", "income_from_house_property", "income_from_other_sources", "gross_total_income",
              "total_deductions", "total_income", "tax_at_slab_rates", "rebate_87A", "cess", "relief_89", "net_tax",
              "interest_234A", "interest_234B", "interest_234C", "fee_234F", "total_liability", "tax_payable", "refund")


def compare_with_winman(t: Taxpayer, regime: str, winman: dict[str, int]) -> dict:
    """Line-by-line difference. Lines missing from `winman` are reported, not assumed equal."""
    unknown = sorted(set(winman) - set(COMPARABLE))
    if unknown:
        raise ValueError(f"Unknown lines {unknown}. Allowed: {list(COMPARABLE)}")
    if not winman:
        raise ValueError("Give at least one Winman figure to compare")
    issues = eligibility_issues(t)
    if issues:
        return {"match": False, "issues": issues}
    r = compute_regime(t, regime)
    ours = {**r, "income_from_salary": r["salary"]["income_from_salary"],
            "income_from_other_sources": r["other_sources"]["income_from_other_sources"],
            "total_deductions": r["deductions_chapter_via"]["total_allowed"]}
    differences = [{"line": k, "prosperr": ours.get(k), "winman": winman[k],
                    "difference": None if ours.get(k) is None else ours[k] - winman[k]}
                   for k in COMPARABLE if k in winman and ours.get(k) != winman[k]]
    return {"match": not differences and not r["issues"], "regime": regime, "issues": r["issues"],
            "differences": differences, "not_compared": [k for k in COMPARABLE if k not in winman]}
