"""Facts nobody gave, common to both forms. Only what can change this person's tax or form is asked."""
from collections.abc import Iterator

from ..common import RULES, to_date
from .case import Ask, Case, not_given, rupees

FORM_FACTS = {
    "has_foreign_assets_or_income": "any asset, bank account, employer shares or income abroad",
    "is_company_director": "director of a company",
    "held_unlisted_shares": "held shares of an unlisted company",
    "has_business_income": "business, freelance or professional income, or trading in F&O",
    "has_other_capital_gains_or_losses": "sold shares, funds, property, gold or crypto (apart from ltcg_112a)",
    "has_brought_forward_loss": "a loss from an earlier year, or one to carry forward",
    "has_lottery_or_other_special_rate_income": "winnings from a lottery, game show, betting or online games",
    "has_section_5a_or_89a_income": "income shared with a spouse under the Goa civil code, or a retirement account abroad",
    "has_tds_194n_or_deferred_esop_tax": "TDS on cash withdrawals (194N), or start-up shares with tax put off",
}
OTHER_INCOME = {"savings_interest": "savings interest", "deposit_interest": "FD and RD interest", "dividend": "dividends",
                "family_pension": "family pension", "other": "other income, such as interest on a tax refund"}


def questions(case: Case) -> Iterator[Ask]:
    yield from _form(case)
    yield from _income(case)
    yield from _tax_paid(case)
    yield from _details_of_what_was_given(case)
    if case.old_matters:
        yield from _old_regime(case)


def _form(case: Case) -> Iterator[Ask]:
    t = case.t
    if not case.is_itr2:
        if not_given(t, "resident_ordinarily"):
            yield Ask("residence", "Has the person lived in India in this and recent years, or was any long time spent abroad?",
                      "The result assumes a resident and ordinarily resident person. Anyone else needs ITR-2", ["resident_ordinarily"])
        if missing := not_given(t, *FORM_FACTS):
            yield Ask("form", "Yes or no for each, for the year Apr 2025 to Mar 2026: " + "; ".join(FORM_FACTS[m] for m in missing) + "?",
                      "With any one of these, ITR-1 cannot be used", missing)
        return
    if not_given(t, "residence"):
        yield Ask("residence", "How many days was the person in India from Apr 2025 to Mar 2026, and in the years before?",
                  "The result assumes a resident. Use residential_status if any time was spent abroad", ["residence"])
    if not_given(t, "has_business_income"):
        yield Ask("business", "Any business, freelance or professional income, or trading in F&O?", "ITR-2 cannot be used with it",
                  ["has_business_income"])
    missing = not_given(t.disclosures, *([] if case.is_family else ["director_in_company"]), "held_unlisted_shares", "has_foreign_assets")
    if missing:
        yield Ask("disclosures", "Yes or no for each: " + "; ".join({
            "director_in_company": "director of a company", "held_unlisted_shares": "held shares of an unlisted company",
            "has_foreign_assets": "any asset, bank account, signing authority or employer shares abroad in 2025"}[m] for m in missing) + "?",
            "The return must state these. Leaving out a foreign asset can bring a penalty under the Black Money Act",
            [f"disclosures.{m}" for m in missing])
    if t.is_resident and t.disclosures.has_foreign_assets and not_given(t, "foreign_income"):
        yield Ask("foreign_income", "Did the foreign assets earn anything: interest, dividends, rent or a gain on sale? Was tax paid on it abroad?",
                  "A resident is taxed on income from anywhere, and can get credit for the foreign tax", ["foreign_income"])


def _income(case: Case) -> Iterator[Ask]:
    t = case.t
    if not_given(t, "salaries") and not case.is_family:
        yield Ask("salary", "Any salary or pension in the year, from any employer?", "None was given", ["salaries"])
    if missing := not_given(t.other_sources, *OTHER_INCOME):
        yield Ask("other_income", "How much was received of each: " + "; ".join(OTHER_INCOME[m] for m in missing) + "? The AIS lists most of it.",
                  "It is taxable, and the department already has these figures", [f"other_sources.{m}" for m in missing])
    if not_given(t, "house_properties"):
        yield Ask("house", "Does the person own a house or flat? Is it let out, and is there a home loan?",
                  "Rent is taxable, and home loan interest can lower the tax", ["house_properties"])
    if case.is_itr2:
        if missing := not_given(t, "sales", "crypto_sales"):
            what = {"sales": "shares, mutual funds, property, gold or bonds", "crypto_sales": "crypto"}
            yield Ask("sales", f"Was anything sold in the year: {' or '.join(what[m] for m in missing)}?", "Gains are taxed, and losses can be carried forward",
                      missing)
        missing = [*not_given(t.other_sources, "gifts", "flat_rate_income"), *([] if case.is_family else not_given(t, "income_of_others"))]
        if missing:
            what = {"gifts": "gifts above Rs 50,000 from people who are not relatives", "flat_rate_income": "lottery, betting or online game winnings",
                    "income_of_others": "income of a minor child, or from money given to the spouse"}
            yield Ask("special_income", "Any of these: " + "; ".join(what[m] for m in missing) + "?", "They are taxed in this return",
                      [m if m == "income_of_others" else f"other_sources.{m}" for m in missing])
        if missing := not_given(t, "losses_brought_forward"):
            yield Ask("losses", "Did last year's return carry forward any loss (Schedule CFL)?", "It can lower this year's tax", missing)
        if not_given(t, "agricultural_income"):
            yield Ask("farm_income", "Any income from farming?", "It is exempt but can raise the tax rate on other income", ["agricultural_income"])
    elif missing := not_given(t, "ltcg_112a", "agricultural_income"):
        what = {"ltcg_112a": "long-term gain on listed shares or equity funds", "agricultural_income": "income from farming"}
        yield Ask("exempt_income", f"Any {' or '.join(what[m] for m in missing)}?", "It must be shown, and above a limit ITR-1 cannot be used", missing)


def _tax_paid(case: Case) -> Iterator[Ask]:
    t = case.t
    missing = not_given(t, *(["tds_tcs"] if not (case.is_itr2 and t.tds_details) else []), "advance_tax", "self_assessment_tax")
    if missing:
        what = {"tds_tcs": "TDS and TCS (Form 26AS)", "advance_tax": "advance tax paid by 31 Mar 2026, with dates",
                "self_assessment_tax": "tax paid by challan from 1 Apr 2026, with dates"}
        yield Ask("tax_paid", "How much tax was already paid: " + "; ".join(what[m] for m in missing) + "?",
                  "The refund, the balance to pay and the interest all depend on it", missing)
    if (t.filing_date > to_date(RULES["due_date"]) and not_given(t, "meets_other_filing_condition")
            and case.usable and not any(r.get("fee_234F") for r in case.usable)):
        yield Ask("must_file", "In the year, did the person deposit over Rs 1 crore in current accounts or Rs 50 lakh in savings accounts, or spend "
                  "over Rs 2 lakh on foreign travel or Rs 1 lakh on electricity?", "Then a return was compulsory, and the late fee applies",
                  ["meets_other_filing_condition"])


def _details_of_what_was_given(case: Case) -> Iterator[Ask]:
    t, limits = case.t, RULES["retirement_exempt_limits"]
    lowest = min(limits.values())
    for i, s in enumerate(t.salaries, 1):
        unexplained = s.exempt_allowances_both_regimes - (s.retirement_pay.total if s.retirement_pay else 0)
        if unexplained > lowest:
            yield Ask(f"exempt_salary:{i}", f"What makes up the {rupees(unexplained)} of exempt salary: gratuity, leave encashment, commuted pension, "
                      "voluntary retirement or something else? Was any of it exempt in an earlier year too?",
                      f"Each has its own limit, such as {rupees(limits['gratuity'])} for a non-government gratuity. No limit was applied",
                      [f"salaries[{i}].retirement_pay"])
        if not_given(s, "employer_category") and (s.employer_nps_80ccd2 or s.entertainment_allowance or s.retirement_pay):
            yield Ask(f"employer:{i}", "Is the employer the central or a state government, a public sector company or private?",
                      "The limits for employer NPS and retirement payments differ. The result assumes a private employer",
                      [f"salaries[{i}].employer_category"])


def _old_regime(case: Case) -> Iterator[Ask]:
    """Asked only while the old regime can still win."""
    t, d, caps = case.t, case.t.deductions, RULES["deductions"]
    why = "The old regime allows it, so it can change which regime is cheaper"
    if not_given(t, "deductions"):
        yield Ask("deductions", "Any of these: PF, PPF, ELSS, life insurance or home loan principal (80C); own NPS; health insurance for self or parents "
                  "(80D); education loan interest (80E); donations (80G); disability or serious illness in the family?", why, ["deductions"])
    for i, s in enumerate(t.salaries, 1):
        at = f"salaries[{i}]."
        if s.employer_category != "pensioner" and not_given(s, "hra_received") and not d.rent_paid_80gg:
            yield Ask(f"hra:{i}", "Did the salary include HRA, and was rent paid? If so: the HRA, the rent, basic pay and the city.", why,
                      [at + f for f in ("hra_received", "rent_paid", "basic_plus_da", "metro")])
        elif s.hra_received and not_given(s, "rent_paid"):
            yield Ask(f"rent:{i}", f"HRA of {rupees(s.hra_received)} was received. How much rent was paid?", "Without rent, all of the HRA is taxed",
                      [at + "rent_paid"])
        elif s.hra_received and s.rent_paid and not_given(s, "metro"):
            yield Ask(f"city:{i}", "Is the rented home in Mumbai, Delhi, Kolkata or Chennai?", "The HRA limit is 50% of basic pay there and 40% elsewhere",
                      [at + "metro"])
    cap = RULES["house_property"]["self_occupied_interest_cap_repairs_or_old_loan"]
    for i, h in enumerate(t.house_properties, 1):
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
    if d.section_80ddb > caps["80ddb_cap"] and not_given(d, "section_80ddb_patient_senior"):
        yield Ask("patient_age", "Was the patient 60 or older in the year?", "The 80DDB limit is then Rs 1,00,000 instead of Rs 40,000",
                  ["deductions.section_80ddb_patient_senior"])
