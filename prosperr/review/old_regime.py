"""Facts nobody gave that matter only in the old regime. They are asked only while that regime can still win."""
from collections.abc import Iterator

from ..common import RULES
from .case import Ask, Case, not_given, rupees

# What to ask, and the fields any one of which answers it.
DEDUCTIONS = {
    "PF, PPF, ELSS, life insurance, home loan principal or school fees (80C)": ["section_80c"],
    "own NPS": ["section_80ccd1b", "section_80ccd1"],
    "health insurance or a check-up for self, spouse or children (80D)": ["section_80d_self_family", "preventive_checkup_self_family",
                                                                          "medical_expense_self_family_senior"],
    "health insurance or medical costs of parents (80D)": ["section_80d_parents", "preventive_checkup_parents", "medical_expense_parents_senior"],
    "education loan interest (80E)": ["section_80e"],
    "donations (80G)": ["donations_80g_50_with_limit", "donations_80g_50_no_limit", "donations_80g_100_with_limit", "donations_80g_100_no_limit"],
    "a dependant with a disability (80DD)": ["section_80dd"],
    "own disability (80U)": ["section_80u"],
    "treatment of a serious illness (80DDB)": ["section_80ddb"],
}
NOT_FOR_FAMILIES = ("own NPS", "health insurance or medical costs of parents (80D)", "education loan interest (80E)", "own disability (80U)")


def questions(case: Case) -> Iterator[Ask]:
    if not case.old_matters:
        return
    t, d, caps = case.t, case.t.deductions, RULES["deductions"]
    cities = RULES["hra_50_percent_cities"]
    why = "The old regime allows it, so it can change which regime is cheaper"
    missing = {what: names for what, names in DEDUCTIONS.items()
               if len(not_given(d, *names)) == len(names) and not (case.is_family and what in NOT_FOR_FAMILIES)}
    if missing:
        yield Ask("deductions", f"Any of these in the year: {'; '.join(missing)}?", why, [f"deductions.{names[0]}" for names in missing.values()])
    for i, s in enumerate(t.salaries, 1):
        at = f"salaries[{i}]."
        if s.employer_category != "pensioner" and not_given(s, "hra_received") and not d.rent_paid_80gg:
            yield Ask(f"hra:{i}", "Did the salary include HRA, and was rent paid? If so: the HRA, the rent, basic pay and the city.", why,
                      [at + f for f in ("hra_received", "rent_paid", "basic_plus_da", "metro")])
        elif s.hra_received and not_given(s, "rent_paid"):
            yield Ask(f"rent:{i}", f"HRA of {rupees(s.hra_received)} was received. How much rent was paid?", "Without rent, all of the HRA is taxed",
                      [at + "rent_paid"])
        elif s.hra_received and s.rent_paid and not_given(s, "metro"):
            yield Ask(f"city:{i}", f"Is the rented home in {', '.join(cities[:-1])} or {cities[-1]}?", "The HRA limit is 50% of basic pay there and 40% elsewhere",
                      [at + "metro"])
    cap = RULES["house_property"]["self_occupied_interest_cap_repairs_or_old_loan"]
    for i, h in enumerate(t.house_properties, 1):
        if h.kind == "self_occupied" and not_given(h, "loan_interest"):
            yield Ask(f"home_loan_interest:{i}", "Is there a home loan on the house lived in? If so, how much interest was paid in the year?", why,
                      [f"house_properties[{i}].loan_interest"])
        if h.kind == "self_occupied" and h.loan_interest > cap and not_given(h, "repairs_or_pre_1999_loan"):
            yield Ask(f"home_loan_use:{i}", "Was the home loan for buying or building the house, and was the house completed within 5 years?",
                      f"If it was for repairs, or the house took longer, only {rupees(cap)} of interest is allowed",
                      [f"house_properties[{i}].repairs_or_pre_1999_loan"])
    if (d.section_80ee or d.section_80eea) and d.home_loan is None:
        yield Ask("home_loan", "For 80EE or 80EEA: when was the loan sanctioned and for how much, what was the house's stamp value, and was another house "
                  "owned on that date?", "The deduction was allowed without checking these conditions of the Act", ["deductions.home_loan"])
    if d.section_80eeb and d.vehicle_loan_sanctioned_on is None:
        yield Ask("vehicle_loan", "When was the electric vehicle loan sanctioned?", "80EEB is only for loans of 1 Apr 2019 to 31 Mar 2023",
                  ["deductions.vehicle_loan_sanctioned_on"])
    parents = d.section_80d_parents + d.preventive_checkup_parents + d.medical_expense_parents_senior
    if parents and not_given(d, "parents_senior") and (parents > caps["80d_cap"] or d.medical_expense_parents_senior):
        yield Ask("parents_age", "Was either parent 60 or older in the year?", "The 80D limit for parents is then Rs 50,000 instead of Rs 25,000",
                  ["deductions.parents_senior"])
    own = d.section_80d_self_family + d.preventive_checkup_self_family + d.medical_expense_self_family_senior
    if (own > caps["80d_cap"] or d.medical_expense_self_family_senior) and not_given(d, "self_family_has_senior"):
        yield Ask("spouse_age", "Was the husband or wife 60 or older in the year?", "The 80D limit for the family is then Rs 50,000 instead of Rs 25,000",
                  ["deductions.self_family_has_senior"])
    if d.section_80dd != "none" and not caps["80dd_is_flat"] and not_given(d, "section_80dd_spent"):
        yield Ask("dependant_cost", "How much was spent in the year on the dependant with a disability, or paid into an approved scheme for them?",
                  "The deduction is now the amount spent, up to the limit, and no longer a flat sum (s.127 of the new Act)", ["deductions.section_80dd_spent"])
    if d.section_80ddb > caps["80ddb_cap"] and not_given(d, "section_80ddb_patient_senior"):
        yield Ask("patient_age", "Was the patient 60 or older in the year?", "The 80DDB limit is then Rs 1,00,000 instead of Rs 40,000",
                  ["deductions.section_80ddb_patient_senior"])
