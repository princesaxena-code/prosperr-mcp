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
        (t.ltcg_112a > RULES["ltcg_112a_limit"], "LTCG u/s 112A above Rs 1.25 lakh: use ITR-2"),
        (t.has_other_capital_gains_or_losses, "Capital gains or losses other than LTCG u/s 112A: use ITR-2"),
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


def hra_exemption(s) -> int:
    """s.10(13A): least of HRA received, rent less 10% of basic + DA, and 50% / 40% of basic + DA."""
    return max(0, min(s.hra_received, s.rent_paid - pct(s.basic_plus_da, 10),
                      pct(s.basic_plus_da, 50 if s.metro else 40)))


def _salary(t: Taxpayer, regime: str) -> dict:
    old = regime == "old"
    gross = sum(s.gross_salary for s in t.salaries)
    hra = sum(hra_exemption(s) for s in t.salaries) if old else 0
    exempt = sum(s.exempt_allowances_both_regimes for s in t.salaries)
    if old:
        exempt += sum(s.other_exempt_allowances_old_regime_only for s in t.salaries)
    net = max(0, gross - hra - exempt)
    standard = min(RULES[regime]["standard_deduction"], net)
    entertainment = professional = 0
    if old:
        entertainment = min(RULES["deductions"]["entertainment_cap"], sum(
            min(s.entertainment_allowance, s.basic_plus_da // 5) for s in t.salaries
            if s.employer_category in ("central_government", "state_government", "psu")), net - standard)
        professional = min(sum(s.professional_tax for s in t.salaries), net - standard - entertainment)
    return {"gross_salary": gross, "hra_exemption": hra, "other_exempt_allowances": exempt,
            "standard_deduction": standard, "entertainment_allowance": entertainment,
            "professional_tax": professional,
            "income_from_salary": net - standard - entertainment - professional}


def _self_occupied_interest(t: Taxpayer) -> int:
    """Interest allowed u/s 24(b) on self-occupied property, old regime."""
    r = RULES["house_property"]
    own = [h for h in t.house_properties if h.kind == "self_occupied"]
    normal = sum(h.loan_interest for h in own if not h.repairs_or_pre_1999_loan)
    restricted = min(sum(h.loan_interest for h in own if h.repairs_or_pre_1999_loan),
                     r["self_occupied_interest_cap_repairs_or_old_loan"])
    return min(normal + restricted, r["self_occupied_interest_cap"])


def _house_property(t: Taxpayer, regime: str) -> int:
    """Net income (or loss) under the head, before set-off against other heads."""
    rate, total = RULES["house_property"]["standard_deduction_percent"], 0
    for h in t.house_properties:
        total += h.arrears_of_rent_received - pct(h.arrears_of_rent_received, rate)
        if h.kind == "let_out":
            annual_value = max(0, h.annual_rent - h.unrealised_rent - h.municipal_taxes_paid)
            total += annual_value - pct(annual_value, rate) - h.loan_interest
    # The new regime allows no s.24(b) interest on self-occupied property.
    return total - (_self_occupied_interest(t) if regime == "old" else 0)


def _deductions(t: Taxpayer, regime: str, age: int, gti: int, warnings: list) -> dict:
    """Chapter VI-A. `gti` excludes LTCG u/s 112A, against which no deduction is allowed."""
    d, r = t.deductions, RULES["deductions"]
    employed = [s for s in t.salaries if s.employer_category != "pensioner"]
    out = {"80CCD(2)": 0}
    for s in employed:
        rate = RULES[regime]["employer_nps_percent"]
        if regime == "old" and s.employer_category in ("central_government", "state_government"):
            rate = RULES["old"]["employer_nps_percent_government"]
        out["80CCD(2)"] += min(s.employer_nps_80ccd2, pct(s.basic_plus_da, rate))
    if out["80CCD(2)"] < sum(s.employer_nps_80ccd2 for s in t.salaries):
        warnings.append("Employer NPS above the percentage limit was not deducted; check basic_plus_da is filled in")
    central = sum(s.gross_salary for s in t.salaries if s.employer_category == "central_government")
    out["80CCH"] = min(d.section_80cch, central * r["80cch_per_mille_of_salary"] // 1000)

    if regime == "old":
        if employed:
            nps_cap = pct(sum(s.basic_plus_da for s in employed), r["80ccd1_percent_of_salary"])
        else:
            nps_cap = pct(gti, r["80ccd1_percent_of_gti_non_employee"])
        out["80C/80CCC/80CCD(1)"] = min(d.section_80c + min(d.section_80ccd1, nps_cap), r["80c_group_cap"])
        out["80CCD(1B)"] = min(d.section_80ccd1b, r["80ccd1b_cap"])

        own_senior = age >= 60 or d.self_family_has_senior
        own_checkup = min(d.preventive_checkup_self_family, r["80d_preventive_cap"])
        parent_checkup = min(d.preventive_checkup_parents, r["80d_preventive_cap"])
        own = d.section_80d_self_family + (d.medical_expense_self_family_senior if own_senior else 0)
        parents = d.section_80d_parents + (d.medical_expense_parents_senior if d.parents_senior else 0)
        own_cap = r["80d_cap_senior" if own_senior else "80d_cap"]
        parent_cap = r["80d_cap_senior" if d.parents_senior else "80d_cap"]
        # The Rs 5,000 check-up limit is shared, so use it wherever there is room.
        out["80D"] = min(own, own_cap) + min(parents, parent_cap) + min(
            r["80d_preventive_cap"], min(own_checkup, max(0, own_cap - own)) + min(parent_checkup, max(0, parent_cap - parents)))

        flat = {"none": 0, "disability": r["disability"], "severe": r["severe_disability"]}
        out["80DD"], out["80U"] = flat[d.section_80dd], flat[d.section_80u]
        out["80DDB"] = min(d.section_80ddb, r["80ddb_cap_senior" if d.section_80ddb_patient_senior else "80ddb_cap"])
        out["80E"] = d.section_80e
        if d.section_80ee or d.section_80eea:
            if _self_occupied_interest(t) < RULES["house_property"]["self_occupied_interest_cap"]:
                warnings.append("80EE/80EEA not allowed: the Rs 2 lakh home loan interest limit u/s 24(b) must be used up first")
            else:
                out["80EE"] = min(d.section_80ee, r["80ee_cap"])
                out["80EEA"] = min(d.section_80eea, r["80eea_cap"])
        out["80EEB"] = min(d.section_80eeb, r["80eeb_cap"])
        out["80GGA"], out["80GGC"] = d.section_80gga, d.section_80ggc
        o = t.other_sources
        if age >= 60:
            out["80TTB"] = min(o.savings_interest + o.deposit_interest, r["80ttb_cap"])
        else:
            out["80TTA"] = min(o.savings_interest, r["80tta_cap"])
        _donations_and_rent(t, gti, out, warnings)
    out = {k: v for k, v in out.items() if v}
    out["total_allowed"] = min(sum(out.values()), gti)
    return out


def _donations_and_rent(t: Taxpayer, gti: int, out: dict, warnings: list) -> None:
    """80G and 80GG each depend on income after the other, so repeat until settled."""
    d, r = t.deductions, RULES["deductions"]
    rent = d.rent_paid_80gg
    if rent and any(s.hra_received for s in t.salaries):
        warnings.append("80GG not allowed: HRA was received")
        rent = 0
    others = sum(out.values())
    g = gg = 0
    for _ in range(20):
        limit = pct(max(0, gti - others - gg), r["80g_qualifying_percent"])
        full = min(d.donations_80g_100_with_limit, limit)
        half = min(d.donations_80g_50_with_limit, limit - full)
        g = d.donations_80g_100_no_limit + pct(d.donations_80g_50_no_limit, 50) + full + pct(half, 50)
        income = max(0, gti - others - g)
        gg = max(0, min(rent - pct(income, r["80gg_rent_less_income_percent"]), r["80gg_cap"],
                        pct(income, r["80gg_income_percent"])))
    out["80G"], out["80GG"] = g, gg


def _tax(income: int, ltcg: int, regime: str, age: int) -> tuple[int, int, int]:
    """(slab tax, 87A rebate, cess). LTCG here is within the tax-free limit. It is left out of
    the new regime's Rs 12 lakh test but counts in the old regime's Rs 5 lakh test
    (validation rules 191 and 23)."""
    rules = RULES[regime]
    slab, limit, rebate = slab_tax(income, _slabs(regime, age)), rules["rebate_income_limit"], 0
    if income + (ltcg if regime == "old" else 0) <= limit:
        rebate = min(slab, rules["rebate_max"])
    elif rules["rebate_marginal_relief"]:
        rebate = max(0, slab - (income - limit))
    return slab, rebate, pct(slab - rebate, RULES["cess_percent"])


def _slabs(regime: str, age: int) -> list:
    if regime == "new":
        return RULES["new"]["slabs"]
    return RULES["old"]["slabs_80_plus" if age >= 80 else "slabs_60_to_79" if age >= 60 else "slabs_below_60"]


def _interest_and_fee(t: Taxpayer, tax: int, age: int, total_income: int, gti: int, exemption: int, tax_without) -> dict:
    """Interest u/s 234A/B/C (1% simple, Rule 119A rounding) and the 234F fee.
    `tax_without(x)` is the tax if income were lower by x; 234C uses it to leave out
    dividend that had not yet been received on an instalment date."""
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
        periods = t.other_sources.dividend_by_period or [0] * 5
        for i, q in enumerate(a["instalments"]):
            later = sum(periods[i + 1:])
            # Dividend after 15 March is left out only if its tax was paid by 31 March.
            if i == 3 and advance < assessed:
                later = 0
            due_tax = max(0, tax_without(later) - t.tds_tcs) if later else assessed
            paid = sum(p.amount for p in t.advance_tax if p.paid_on <= _d(q["pay_by"]))
            if paid * 100 < due_tax * q["safe_percent"]:
                i234c += one_percent(due_tax * q["required_percent"] // 100 - paid) * q["months"]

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

    ltcg = t.ltcg_112a
    normal_gti = salary["income_from_salary"] + house + other
    deductions = _deductions(t, regime, age, normal_gti, warnings)
    taxable = round10(normal_gti - deductions["total_allowed"])
    too_high = taxable > RULES["itr1_income_limit"]  # rule 117: the limit excludes LTCG
    if too_high:
        issues.append("Total income is above Rs 50 lakh: use ITR-2 (surcharge is not computed here)")

    result = {
        "regime": regime, "usable": not issues, "issues": issues, "warnings": warnings,
        "salary": salary, "income_from_house_property": house,
        "other_sources": {"family_pension_deduction": pension_deduction, "income_from_other_sources": other},
        "ltcg_112a_tax_free": ltcg, "gross_total_income": normal_gti + ltcg,
        "deductions_chapter_via": deductions, "total_income": taxable + ltcg,
        "income_taxed_at_slab_rates": taxable,
    }
    if too_high:
        return result

    slab, rebate, cess = _tax(taxable, ltcg, regime, age)
    after_rebate = slab - rebate
    relief = min(t.relief_section_89, after_rebate + cess)
    tax = after_rebate + cess - relief

    def tax_without(amount: int) -> int:
        s, rb, c = _tax(max(0, taxable - amount), ltcg, regime, age)
        return max(0, s - rb + c - relief)

    charges = _interest_and_fee(t, tax, age, taxable + ltcg, normal_gti + ltcg, _slabs(regime, age)[0][0], tax_without)
    if charges["interest_234C"] and o.dividend and o.dividend_by_period is None:
        warnings.append("234C may be overstated: give dividend_by_period to leave out dividend received after each instalment date")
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


COMPARABLE = ("hra_exemption", "income_from_salary", "income_from_house_property", "income_from_other_sources", "gross_total_income",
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
    ours = {**r, "hra_exemption": r["salary"]["hra_exemption"], "income_from_salary": r["salary"]["income_from_salary"],
            "income_from_other_sources": r["other_sources"]["income_from_other_sources"],
            "total_deductions": r["deductions_chapter_via"]["total_allowed"]}
    differences = [{"line": k, "prosperr": ours.get(k), "winman": winman[k],
                    "difference": None if ours.get(k) is None else ours[k] - winman[k]}
                   for k in COMPARABLE if k in winman and ours.get(k) != winman[k]]
    return {"match": not differences and not r["issues"], "regime": regime, "issues": r["issues"],
            "differences": differences, "not_compared": [k for k in COMPARABLE if k not in winman]}
