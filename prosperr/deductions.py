"""Chapter VI-A deductions."""
from datetime import date

from .common import RULES, in_words, pct, to_date
from .income import self_occupied_interest
from .models import CommonFacts, HomeLoan


def _loan_refusal(section: str, sanctioned_on: date | None, loan: HomeLoan | None = None) -> str | None:
    """Why the loan does not qualify for 80EE, 80EEA or 80EEB. None if it does, or if its details were not given."""
    r = RULES["deductions"][f"{section.lower()}_loan"]
    if sanctioned_on and not to_date(r["sanctioned_from"]) <= sanctioned_on <= to_date(r["sanctioned_to"]):
        return f"the loan was not sanctioned between {in_words(r['sanctioned_from'])} and {in_words(r['sanctioned_to'])}"
    if loan and loan.owned_a_house_then:
        return "another house was owned when the loan was sanctioned"
    if loan and loan.house_value > r["house_value_up_to"]:
        return f"the house is valued above Rs {r['house_value_up_to']}"
    if loan and loan.loan_amount > r.get("loan_up_to", loan.loan_amount):
        return f"the loan is above Rs {r['loan_up_to']}"
    return None


def _loan_interest(t: CommonFacts, warnings: list) -> dict:
    """80EE, 80EEA and 80EEB."""
    d, r, out = t.deductions, RULES["deductions"], {}
    loan, sanctioned = d.home_loan, d.home_loan and d.home_loan.sanctioned_on
    for section, amount, refusal in (("80EE", d.section_80ee, _loan_refusal("80EE", sanctioned, loan)),
                                     ("80EEA", d.section_80eea, _loan_refusal("80EEA", sanctioned, loan)),
                                     ("80EEB", d.section_80eeb, _loan_refusal("80EEB", d.vehicle_loan_sanctioned_on))):
        if not amount:
            continue
        if section != "80EEB" and self_occupied_interest(t) < RULES["house_property"]["self_occupied_interest_cap"]:
            refusal = "the Rs 2 lakh home loan interest limit u/s 24(b) must be used up first"
        if refusal:
            warnings.append(f"{section} not allowed: {refusal}")
        else:
            out[section] = min(amount, r[f"{section.lower()}_cap"])
    return out


def chapter_via_deductions(t: CommonFacts, regime: str, age: int, gti: int, warnings: list, for_units: int = 0,
                           interest_left: int | None = None) -> dict:
    """Chapter VI-A. `gti` excludes LTCG u/s 112A, against which no deduction is allowed. `for_units` are deductions for business profits,
    worked out elsewhere, that lower the limits of 80G and 80GG. `interest_left` is the income with interest in it after losses:
    s.80TTA(1) and 80TTB(1) allow only interest that the gross total income includes."""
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
    # The new regime keeps only the Government's contribution, s.80CCH(2): see s.115BAC(2)(i).
    agniveer = d.section_80cch_government + (d.section_80cch if regime == "old" else 0)
    out["80CCH"] = min(agniveer, (central * r["80cch_per_mille_of_salary"] + 500) // 1000)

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
        if not r["80dd_is_flat"]:
            out["80DD"] = min(out["80DD"], d.section_80dd_spent)
        out["80DDB"] = min(d.section_80ddb, r["80ddb_cap_senior" if d.section_80ddb_patient_senior else "80ddb_cap"])
        out["80E"] = d.section_80e
        out |= _loan_interest(t, warnings)
        out["80GGA"], out["80GGC"] = d.section_80gga, d.section_80ggc
        o = t.other_sources
        if age >= 60:
            out["80TTB"] = min(o.savings_interest + o.deposit_interest, r["80ttb_cap"])
        elif getattr(t, "status", "individual") != "firm":  # s.80TTA(1): individuals and families
            out["80TTA"] = min(o.savings_interest, r["80tta_cap"])
        for section in ("80TTA", "80TTB"):
            if interest_left is not None and out.get(section, 0) > interest_left:
                warnings.append(f"{section} lowered to Rs {interest_left}: losses have used up the rest of the interest income, so gross total income no longer has it")
                out[section] = interest_left
        _donations_and_rent(t, max(0, gti - for_units), out, warnings)
    out = {k: v for k, v in out.items() if v}
    out["total_allowed"] = min(sum(out.values()), gti)
    return out


def _donations_and_rent(t: CommonFacts, gti: int, out: dict, warnings: list) -> None:
    """80G and 80GG each depend on income after the other, so repeat until settled. In whole rupees they may never settle. The last
    80G is then kept with the 80GG it was worked out from."""
    d, r = t.deductions, RULES["deductions"]
    rent, rent_cap = d.rent_paid_80gg, r["80gg_cap_per_month"] * d.rent_months_80gg
    if rent and any(s.hra_received for s in t.salaries):
        warnings.append("80GG not allowed: HRA was received")
        rent = 0
    others = sum(out.values())
    g = gg = next_gg = 0
    for _ in range(20):
        gg = next_gg
        limit = pct(max(0, gti - others - gg), r["80g_qualifying_percent"])
        full = min(d.donations_80g_100_with_limit, limit)
        half = min(d.donations_80g_50_with_limit, limit - full)
        g = d.donations_80g_100_no_limit + pct(d.donations_80g_50_no_limit, 50) + full + pct(half, 50)
        income = max(0, gti - others - g)
        next_gg = max(0, min(rent - pct(income, r["80gg_rent_less_income_percent"]), rent_cap,
                             pct(income, r["80gg_income_percent"])))
    out["80G"], out["80GG"] = g, gg
