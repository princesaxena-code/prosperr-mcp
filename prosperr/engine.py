"""ITR-1 computation for AY 2026-27: original, belated, revised and updated returns. Pure functions: no I/O apart from the rules file."""
import json
from datetime import date
from pathlib import Path

from .models import RevisedReturn, Taxpayer, UpdatedReturn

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


def _month(d: date) -> int:
    """Months on one running count, so that a period can cross into the next year."""
    return d.year * 12 + d.month


def _tiered_fee(f: dict, total_income: int) -> int:
    return f["up_to_limit"] if total_income <= f["income_limit"] else f["above_limit"]


def eligibility_issues(t: Taxpayer, last_payment_date: date | None = None, first_return_is_updated: bool = False) -> list[str]:
    """`last_payment_date` is the latest date a self-assessment challan can carry: the filing date
    of the return being computed, or of the earlier return in the case of an updated return."""
    paid_up_to = last_payment_date or t.filing_date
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
        (t.filing_date > _d(RULES["belated_last_date"]) and not first_return_is_updated,
         "A first return filed after 31 Dec 2026 must be an updated return (ITR-U): use compute_updated_return"),
        (t.filing_date <= _d(RULES["fy_end"]), "Filing date must be after 31 Mar 2026"),
        (any(not _d(RULES["fy_start"]) <= p.paid_on <= _d(RULES["fy_end"]) for p in t.advance_tax),
         "Advance tax dates must fall between 1 Apr 2025 and 31 Mar 2026"),
        (any(not _d(RULES["fy_end"]) < p.paid_on <= paid_up_to for p in t.self_assessment_tax),
         "Self-assessment tax dates must be after 31 Mar 2026 and not after the date of the return they were claimed in"),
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


def _instalment_interest(t: Taxpayer, assessed: int, tax_without) -> int:
    """s.234C. `tax_without(x)` is the tax if income were lower by x; it leaves out dividend
    that had not yet been received on an instalment date."""
    a, total = RULES["advance_tax"], 0
    advance = sum(p.amount for p in t.advance_tax)
    periods = t.other_sources.dividend_by_period or [0] * 5
    for i, q in enumerate(a["instalments"]):
        later = sum(periods[i + 1:])
        # Dividend after 15 March is left out only if its tax was paid by 31 March.
        if i == 3 and advance < assessed:
            later = 0
        due_tax = max(0, tax_without(later) - t.tds_tcs) if later else assessed
        paid = sum(p.amount for p in t.advance_tax if p.paid_on <= _d(q["pay_by"]))
        if paid * 100 < due_tax * q["safe_percent"]:
            total += one_percent(due_tax * q["required_percent"] // 100 - paid) * q["months"]
    return total


def one_percent(base: int) -> int:
    """One month's interest, on the amount rounded down to Rs 100 (Rule 119A)."""
    return max(0, base) // 100


def _late_filing_fee(t: Taxpayer, c: dict) -> int:
    """s.234F, by the date of the first return."""
    late = t.filing_date > _d(RULES["due_date"])
    return _tiered_fee(RULES["late_fee"], c["total_income"]) if late and c["gti"] > c["exemption"] else 0


def _must_pay_advance_tax(c: dict, assessed: int) -> bool:
    """Resident seniors without business income need not pay advance tax (s.207)."""
    return c["age"] < 60 and assessed >= RULES["advance_tax"]["threshold"]


def _interest_and_fee(t: Taxpayer, c: dict, revised_on: date | None = None) -> dict:
    """Interest u/s 234A/B/C (1% simple, Rule 119A rounding), the 234F fee and, on a revised
    return, the 234-I fee. 234A and 234F go by the date of the original return; 234B runs up
    to the return being computed."""
    due, filed_on = _d(RULES["due_date"]), revised_on or t.filing_date
    fee, fee_i, fee_i_after = _late_filing_fee(t, c), 0, _d(RULES["revised_return"]["free_until"])
    if revised_on and revised_on > fee_i_after:
        fee_i = _tiered_fee(RULES["revised_return"]["fee"], c["total_income"])

    assessed = max(0, c["tax"] - t.tds_tcs)
    advance = sum(p.amount for p in t.advance_tax)
    liable = _must_pay_advance_tax(c, assessed)
    charge_b = liable and advance * 100 < assessed * 90
    shortfall = max(0, assessed - advance)
    i234c = _instalment_interest(t, assessed, c["tax_without"]) if liable else 0

    # Walk month by month from April 2026. A self-assessment payment first clears the
    # fee and interest due so far, then reduces the tax on which later interest runs.
    i234a = i234b = applied = to_principal = principal_by_due = 0
    payments = sorted(t.self_assessment_tax, key=lambda p: p.paid_on)
    for month in range(_month(_d(RULES["fy_end"])) + 1, _month(filed_on) + 1):
        if charge_b:
            i234b += one_percent(shortfall - to_principal)
        if _month(due) < month <= _month(t.filing_date):
            i234a += one_percent(shortfall - principal_by_due)
        for p in (p for p in payments if _month(p.paid_on) == month):
            fee_due = (fee if p.paid_on > due else 0) + (fee_i if p.paid_on > fee_i_after else 0)
            charges = max(0, fee_due + i234a + i234b + i234c - applied)
            to_charges = min(p.amount, charges)
            applied += to_charges
            to_principal += p.amount - to_charges
            if p.paid_on <= due:
                principal_by_due = to_principal
    out = {"interest_234A": i234a, "interest_234B": i234b, "interest_234C": i234c, "fee_234F": fee}
    return {**out, "fee_234I": fee_i} if revised_on else out


def _income_and_tax(t: Taxpayer, regime: str) -> tuple[dict, dict | None]:
    """Everything up to net tax: the lines to report, and the figures interest and fees need.
    The second part is None when income is too high for ITR-1."""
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
        return result, None

    slab, rebate, cess = _tax(taxable, ltcg, regime, age)
    after_rebate = slab - rebate
    relief = min(t.relief_section_89, after_rebate + cess)
    tax = after_rebate + cess - relief

    def tax_without(amount: int) -> int:
        s, rb, c = _tax(max(0, taxable - amount), ltcg, regime, age)
        return max(0, s - rb + c - relief)

    result.update({"tax_at_slab_rates": slab, "rebate_87A": rebate, "tax_after_rebate": after_rebate, "cess": cess,
                   "relief_89": relief, "net_tax": tax})
    return result, {"tax": tax, "tax_without": tax_without, "age": age, "total_income": taxable + ltcg,
                    "gti": normal_gti + ltcg, "exemption": _slabs(regime, age)[0][0]}


def _warn_dividend(t: Taxpayer, interest_234c: int, warnings: list) -> None:
    if interest_234c and t.other_sources.dividend and t.other_sources.dividend_by_period is None:
        warnings.append("234C may be overstated: give dividend_by_period to leave out dividend received after each instalment date")


def compute_regime(t: Taxpayer, regime: str, revised_on: date | None = None) -> dict:
    result, c = _income_and_tax(t, regime)
    if c is None:
        return result
    charges = _interest_and_fee(t, c, revised_on)
    _warn_dividend(t, charges["interest_234C"], result["warnings"])
    liability = c["tax"] + sum(charges.values())
    advance = sum(p.amount for p in t.advance_tax)
    self_assessment = sum(p.amount for p in t.self_assessment_tax)
    balance = round10(liability - t.tds_tcs - advance - self_assessment)
    result.update({
        **charges, "total_liability": liability,
        "tds_tcs": t.tds_tcs, "advance_tax": advance, "self_assessment_tax": self_assessment,
        "tax_payable": max(0, balance), "refund": max(0, -balance),
    })
    return result


def _both_regimes(t: Taxpayer, revised_on: date | None = None) -> dict:
    new, old = compute_regime(t, "new", revised_on), compute_regime(t, "old", revised_on)
    usable = [r for r in (new, old) if r["usable"]]
    best = min(usable, key=lambda r: r["total_liability"])["regime"] if usable else None
    return {"assessment_year": RULES["assessment_year"], "eligible": bool(usable), "issues": [],
            "lower_tax_regime": best, "new_regime": new, "old_regime": old}


def _refused(issues: list) -> dict:
    return {"assessment_year": RULES["assessment_year"], "eligible": False, "issues": issues}


def compute_itr1(t: Taxpayer) -> dict:
    issues = eligibility_issues(t)
    return _refused(issues) if issues else _both_regimes(t)


def revised_return_issues(t: Taxpayer, rev: RevisedReturn) -> list[str]:
    checks = [
        (rev.filing_date < t.filing_date, "Revised return cannot be dated before the original return"),
        (rev.filing_date > _d(RULES["revised_return"]["last_date"]),
         "Revised returns close on 31 Mar 2027: use compute_updated_return"),
        (rev.assessment_completed, "A return cannot be revised after the assessment is completed"),
    ]
    return eligibility_issues(t, rev.filing_date) + [message for failed, message in checks if failed]


def compute_revised_return(t: Taxpayer, rev: RevisedReturn) -> dict:
    """s.139(5): the corrected figures replace the original return."""
    issues = revised_return_issues(t, rev)
    if issues:
        return _refused(issues)
    result = _both_regimes(t, rev.filing_date)
    for r in (result["new_regime"], result["old_regime"]):
        if r["usable"] and r["regime"] != rev.original_regime:
            r["warnings"].append("This changes the regime used in the original return. Sources differ on whether a "
                                 "revised return can do that: confirm before filing")
        if rev.refund_received and "refund" in r:
            # The return shows the full corrected refund; the department adjusts what it already paid.
            net = r["tax_payable"] - r["refund"] + rev.refund_received
            r.update({"refund_already_received": rev.refund_received, "refund_to_pay_back": max(0, net),
                      "further_refund": max(0, -net)})
            if net > 0:
                r["warnings"].append("Interest on the excess refund (s.234D) is not computed")
    return {**result, "return_type": "revised"}


def _additional_tax_percent(upd: UpdatedReturn) -> int:
    rules = RULES["updated_return"]
    percent = next(p for last, p in rules["additional_tax"] if upd.filing_date <= _d(last))
    return percent + (rules["notice_148_extra_percent"] if upd.notice_148_reply_by else 0)


def _self_assessment_split(t: Taxpayer, upd: UpdatedReturn) -> int:
    """Tax part of the self-assessment challans claimed in the earlier return."""
    e = upd.earlier_return
    return sum(p.amount for p in t.self_assessment_tax) - e.interest_234a_paid - e.interest_234b_234c_paid - e.fees_paid


def updated_return_issues(t: Taxpayer, upd: UpdatedReturn) -> list[str]:
    rules, e = RULES["updated_return"], upd.earlier_return
    checks = [
        (upd.filing_date > _d(rules["additional_tax"][-1][0]), "Updated returns close on 31 Mar 2031"),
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
            (upd.filing_date < _d(rules["opens_if_no_return_filed"]),
             "A belated return can still be filed until 31 Dec 2026: use compute_itr1"),
            (t.filing_date != upd.filing_date, "With no earlier return, both filing dates must be the date of the updated return"),
            (bool(t.self_assessment_tax), "With no earlier return, self-assessment tax already paid cannot be credited here: work it out by hand"),
        ]
    else:
        checks += [
            (upd.filing_date < _d(rules["opens_if_return_filed"]),
             "A revised return is possible until 31 Mar 2027 without additional tax: use compute_revised_return"),
            (e.filing_date < t.filing_date, "The last valid return cannot be dated before the original return"),
            (e.filing_date > _d(RULES["revised_return"]["last_date"]), "The last valid return must be dated by 31 Mar 2027"),
            (_self_assessment_split(t, upd) < 0,
             "Interest and fees paid with the earlier return are more than its self-assessment tax: check the figures"),
        ]
    return (eligibility_issues(t, e.filing_date if e else None, first_return_is_updated=e is None)
            + [message for failed, message in checks if failed])


def _updated_after_earlier_return(t: Taxpayer, upd: UpdatedReturn, c: dict, warnings: list) -> dict:
    """s.140B(2) and (4). Credits are those of the earlier return, and any refund on it is added
    back. No 234A or 234F: neither applies once a return has been filed."""
    e = upd.earlier_return
    assessed = max(0, c["tax"] - t.tds_tcs)
    advance = sum(p.amount for p in t.advance_tax)
    tax_paid = advance + _self_assessment_split(t, upd) + e.regular_assessment_tax_paid
    refund = e.refund_received or e.refund_claimed

    i234b = i234c = 0
    if _must_pay_advance_tax(c, assessed):
        i234c = _instalment_interest(t, assessed, c["tax_without"])
        if advance * 100 < (assessed + e.refund_received) * 90:
            months = _month(upd.filing_date) - _month(_d(RULES["fy_end"]))
            i234b = one_percent(assessed + e.refund_received - tax_paid) * months
    if e.refund_claimed and not e.refund_received:
        warnings.append("The refund claimed earlier is added back as Form ITR-U requires, on the footing that it will still be paid")
    if e.amount_left_unpaid:
        warnings.append("Tax left unpaid on the earlier return is not included here and must be paid separately")
    return {"interest_234A": 0, "interest_234B": i234b, "interest_234C": i234c, "fee_234F": 0,
            "interest_already_paid": e.interest_234b_234c_paid, "refund_added_back": refund,
            "tax_due": c["tax"] - t.tds_tcs - tax_paid + refund - e.amount_left_unpaid,
            "interest_due": max(0, i234b + i234c - e.interest_234b_234c_paid)}


def compute_updated_return(t: Taxpayer, upd: UpdatedReturn) -> dict:
    """s.139(8A) with tax u/s 140B. The regime is that of the earlier return, or the new regime
    if none was filed: the old regime can be opted for only in a return filed by the due date."""
    issues, e = updated_return_issues(t, upd), upd.earlier_return
    if issues:
        return _refused(issues)
    result, c = _income_and_tax(t, e.regime if e else "new")
    if c is None or not result["usable"]:
        return {**_refused(result["issues"]), "computation": result}

    if e:
        lines = _updated_after_earlier_return(t, upd, c, result["warnings"])
        if t.relief_section_89:
            result["warnings"].append("Relief u/s 89 is allowed only if it was claimed in the earlier return")
    else:
        lines = _interest_and_fee(t, c)
        lines["tax_due"] = c["tax"] - t.tds_tcs - sum(p.amount for p in t.advance_tax)
        lines["interest_due"] = lines["interest_234A"] + lines["interest_234B"] + lines["interest_234C"]
    _warn_dividend(t, lines["interest_234C"], result["warnings"])

    if e and c["tax"] < e.net_tax:
        issues.append("Updated return cannot reduce the tax liability")
    if lines["tax_due"] <= 0:
        issues.append("No tax is due, so an updated return cannot be filed (it cannot claim or increase a refund)")
    result.update({"usable": not issues, **lines})
    if issues:
        return {**_refused(issues), "computation": result}

    # Additional tax is on tax and interest, not on the fee.
    percent, aggregate = _additional_tax_percent(upd), lines["tax_due"] + lines["interest_due"]
    additional = pct(aggregate, percent)
    result.update({"tds_tcs": t.tds_tcs, "tax_and_interest_due": aggregate, "additional_tax_percent": percent,
                   "additional_tax": additional, "total_payable": round10(aggregate + lines["fee_234F"] + additional)})
    return {"assessment_year": RULES["assessment_year"], "return_type": "updated", "eligible": True, "issues": [],
            "computation": result}


COMPARABLE = ("hra_exemption", "income_from_salary", "income_from_house_property", "income_from_other_sources", "gross_total_income",
              "total_deductions", "total_income", "tax_at_slab_rates", "rebate_87A", "cess", "relief_89", "net_tax",
              "interest_234A", "interest_234B", "interest_234C", "fee_234F", "total_liability", "tax_payable", "refund")
COMPARABLE_REVISED = COMPARABLE + ("fee_234I",)
COMPARABLE_UPDATED = COMPARABLE[:-3] + ("tax_due", "interest_due", "additional_tax", "total_payable")


def compare_with_winman(t: Taxpayer, regime: str, winman: dict[str, int], revised: RevisedReturn | None = None,
                        updated: UpdatedReturn | None = None) -> dict:
    """Line-by-line difference. Lines missing from `winman` are reported, not assumed equal."""
    if revised and updated:
        raise ValueError("Give revised or updated, not both")
    comparable = COMPARABLE_REVISED if revised else COMPARABLE_UPDATED if updated else COMPARABLE
    unknown = sorted(set(winman) - set(comparable))
    if unknown:
        raise ValueError(f"Unknown lines {unknown}. Allowed: {list(comparable)}")
    if not winman:
        raise ValueError("Give at least one Winman figure to compare")
    result = (compute_revised_return(t, revised) if revised else compute_updated_return(t, updated) if updated
              else compute_itr1(t))
    r = result.get("computation") if updated else result.get(f"{regime}_regime")
    if r is None:
        return {"match": False, "issues": result["issues"]}
    if r["regime"] != regime:
        raise ValueError(f"This updated return must use the {r['regime']} regime")
    issues = result["issues"] or r["issues"]
    ours = {**r, "hra_exemption": r["salary"]["hra_exemption"], "income_from_salary": r["salary"]["income_from_salary"],
            "income_from_other_sources": r["other_sources"]["income_from_other_sources"],
            "total_deductions": r["deductions_chapter_via"]["total_allowed"]}
    differences = [{"line": k, "prosperr": ours.get(k), "winman": winman[k],
                    "difference": None if ours.get(k) is None else ours[k] - winman[k]}
                   for k in comparable if k in winman and ours.get(k) != winman[k]]
    return {"match": not differences and not issues, "regime": regime, "issues": issues,
            "differences": differences, "not_compared": [k for k in comparable if k not in winman]}
