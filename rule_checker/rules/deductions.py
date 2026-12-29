"""Chapter VI-A."""
from prosperr.common import RULES

from .base import OLD, REGIME, RESIDENT, Rule, born, interest, itr2

S = RULES["sources"]["deductions"]
NOTHING = "The person has no other deduction."


def _lines(regime: str, **facts) -> dict:
    return itr2(regime, **facts)["deductions_chapter_via"]


def _savings(basic_and_da, investments, own_nps, extra_own_nps):
    pay = dict(gross_salary=basic_and_da + 1000000, basic_plus_da=basic_and_da)
    return _lines("old", salaries=[pay], deductions=dict(section_80c=investments, section_80ccd1=own_nps, section_80ccd1b=extra_own_nps))["total_allowed"]


def _nps_no_job(gross_total_income, own_nps):
    return _lines("old", deductions=dict(section_80ccd1=own_nps), **interest(gross_total_income))["total_allowed"]


def _employer_nps(regime, employer, basic_and_da, contribution):
    pay = dict(employer_category=employer, gross_salary=basic_and_da + contribution + 1000000, basic_plus_da=basic_and_da, employer_nps_80ccd2=contribution)
    return _lines(regime, salaries=[pay])["total_allowed"]


def _health(own_age, own_premium, own_checkup, parents_age, parents_premium, parents_checkup, parents_medical_bills):
    d = dict(section_80d_self_family=own_premium, preventive_checkup_self_family=own_checkup, section_80d_parents=parents_premium, preventive_checkup_parents=parents_checkup,
             medical_expense_parents_senior=parents_medical_bills, parents_senior=parents_age >= 60)
    return _lines("old", date_of_birth=born(own_age), deductions=d, **interest(3000000)).get("80D", 0)


def _disability(own_disability, dependant_disability, treatment_cost, patient_age):
    word = {0: "none"}
    d = dict(section_80u=word.get(own_disability) or ("severe" if own_disability >= 80 else "disability" if own_disability >= 40 else "none"),
             section_80dd=word.get(dependant_disability) or ("severe" if dependant_disability >= 80 else "disability" if dependant_disability >= 40 else "none"),
             section_80dd_spent=20000 if dependant_disability else 0, section_80ddb=treatment_cost, section_80ddb_patient_senior=patient_age >= 60)
    return _lines("old", deductions=d, **interest(3000000))["total_allowed"]


def _home_loan(section, sanctioned_on, loan_amount, house_value, owned_another_house, interest_for_year):
    house = dict(kind="self_occupied", loan_interest=interest_for_year)
    facts = dict(house_properties=[house], **interest(5000000))
    within = -itr2("old", **facts)["income_from_house_property"]
    loan = dict(sanctioned_on=sanctioned_on, loan_amount=loan_amount, house_value=house_value, owned_a_house_then=owned_another_house)
    return _lines("old", deductions={f"section_{section.lower()}": interest_for_year - within, "home_loan": loan}, **facts)["total_allowed"]


def _vehicle_loan(sanctioned_on, interest_for_year):
    return _lines("old", deductions=dict(section_80eeb=interest_for_year, vehicle_loan_sanctioned_on=sanctioned_on), **interest(3000000))["total_allowed"]


def _interest_received(age, savings_interest, deposit_interest):
    return _lines("old", date_of_birth=born(age), other_sources=dict(savings_interest=savings_interest, deposit_interest=deposit_interest, other=1000000))["total_allowed"]


def _donations(gross_total_income, full_no_limit, half_no_limit, full_with_limit, half_with_limit):
    d = dict(donations_80g_100_no_limit=full_no_limit, donations_80g_50_no_limit=half_no_limit, donations_80g_100_with_limit=full_with_limit, donations_80g_50_with_limit=half_with_limit)
    return _lines("old", deductions=d, **interest(gross_total_income))["total_allowed"]


def _agniveer(regime, pay):
    share = pay * 30 // 100
    job = dict(employer_category="central_government", gross_salary=pay + share)
    return _lines(regime, salaries=[job], deductions=dict(section_80cch=share, section_80cch_government=share))["total_allowed"]


CLAIMS = {
    "80C": dict(section_80c=50000), "80CCD(1B)": dict(section_80ccd1b=50000), "80CCD(2)": None, "80D": dict(section_80d_self_family=20000), "80DD": dict(section_80dd="disability", section_80dd_spent=20000),
    "80DDB": dict(section_80ddb=30000), "80E": dict(section_80e=50000), "80G": dict(donations_80g_100_no_limit=50000), "80GG": dict(rent_paid_80gg=120000),
    "80GGA": dict(section_80gga=50000), "80GGC": dict(section_80ggc=50000), "80TTA": {}, "80U": dict(section_80u="disability"),
}


def _kept(regime, section):
    pay = dict(gross_salary=1000000, basic_plus_da=500000, employer_nps_80ccd2=50000 if section == "80CCD(2)" else 0)
    lines = _lines(regime, salaries=[pay], other_sources=dict(savings_interest=5000 if section == "80TTA" else 0), deductions=CLAIMS[section] or {})
    return lines["total_allowed"] > 0


def _royalty(filed_on, book_royalty, patent_royalty):
    r = itr2("old", filing_date=filed_on, other_sources={"other": book_royalty + patent_royalty + 500000},
             deductions=dict(section_80qqb=book_royalty, section_80rrb=patent_royalty, claim_royalties_despite_minimum_tax=True))
    return r["deductions_chapter_via"]["total_allowed"]


DEDUCTIONS = [
    Rule("savings", "Both", "Savings and own pension contributions", f"{OLD} The person works for a private company and pays into approved savings and into the National Pension System (NPS). {NOTHING} How much is deductible under sections 80C, 80CCC and 80CCD(1) and (1B) together?",
         {"basic_and_da": "basic pay and dearness allowance for the year", "investments": "payments that qualify under section 80C", "own_nps": "own NPS contribution claimed under section 80CCD(1)",
          "extra_own_nps": "a further own NPS contribution, claimed only under section 80CCD(1B)"}, "deduction in rupees", _savings, S),
    Rule("nps_no_job", "Both", "Own pension contribution without a job", f"{OLD} The person has only interest income, no salary and no business, and pays into the NPS. {NOTHING} How much is deductible under section 80CCD(1) alone, leaving out (1B)?",
         {"gross_total_income": "gross total income", "own_nps": "own NPS contribution"}, "deduction in rupees", _nps_no_job, S),
    Rule("employer_nps", "Both", "Employer's pension contribution", f"{RESIDENT} The employer pays into the person's NPS account; the contribution is part of the salary. How much is deductible under section 80CCD(2)?",
         REGIME | {"employer": "central_government, state_government or other (a private company)", "basic_and_da": "basic pay and dearness allowance for the year", "contribution": "employer's contribution for the year"},
         "deduction in rupees", _employer_nps, f"{RULES['sources']['new']}; {RULES['sources']['old']}"),
    Rule("health", "Both", "Health insurance", "A resident individual has opted out of section 115BAC(1A) (the old regime). How much is deductible under section 80D? Premiums were paid by bank for this year only and check-ups in cash. The person has no spouse or children.",
         {"own_age": "age at the end of the year, 20 to 79, not a year in which 60 is reached", "own_premium": "health insurance premium for oneself", "own_checkup": "preventive health check-up of oneself", "parents_age": "age of both parents",
          "parents_premium": "health insurance premium for the parents", "parents_checkup": "preventive check-up of the parents", "parents_medical_bills": "medical expenses of the parents paid by bank; only if parents_premium is 0"},
         "deduction in rupees", _health, S),
    Rule("disability", "Both", "Disability and serious illness", f"{OLD} How much is deductible under sections 80U, 80DD and 80DDB together? The certificates needed are held, and a specified disease of a dependent parent was treated.",
         {"own_disability": "the person's own disability in per cent, 0 if none", "dependant_disability": "disability of a dependent sibling in per cent, 0 if none; the person spent Rs 20,000 on the sibling's care",
          "treatment_cost": "paid for the treatment of the parent's disease, none of it refunded by an insurer", "patient_age": "the parent's age"}, "deduction in rupees", _disability, S),
    Rule("home_loan", "Both", "Extra deduction for home loan interest", f"{OLD} The person lives in a house bought with a bank loan; it was acquired in time. Interest is first deducted under section 24(b), as far as that section allows. How much is deductible under the other section named in "
         "`section`, on top of that? Every condition not mentioned is met.", {"section": "80EE or 80EEA", "sanctioned_on": "date the loan was sanctioned, YYYY-MM-DD", "loan_amount": "amount of the loan", "house_value": "value of the house, also for stamp duty",
         "owned_another_house": "true if the person owned another house on the date of sanction", "interest_for_year": "interest for the year on the loan"}, "deduction in rupees under the named section", _home_loan, RULES["sources"]["home_and_vehicle_loans"]),
    Rule("vehicle_loan", "Both", "Interest on an electric vehicle loan", f"{OLD} A bank gave the person a loan to buy an electric car. How much interest is deductible under section 80EEB?",
         {"sanctioned_on": "date the loan was sanctioned, YYYY-MM-DD", "interest_for_year": "interest for the year"}, "deduction in rupees", _vehicle_loan, RULES["sources"]["home_and_vehicle_loans"]),
    Rule("interest_received", "Both", "Deduction for bank interest", "A resident individual has opted out of section 115BAC(1A) (the old regime) and has interest from a bank. How much is deductible for it under sections 80TTA and 80TTB?",
         {"age": "age at the end of the year", "savings_interest": "interest on a savings account", "deposit_interest": "interest on fixed deposits"}, "deduction in rupees", _interest_received, S),
    Rule("donations", "Both", "Donations", f"{OLD} All income is interest and {NOTHING.lower()[:-1]}. Donations were made by bank to funds under section 80G. How much is deductible?",
         {"gross_total_income": "gross total income, a multiple of 1,000", "full_no_limit": "donations deductible in full, to which sub-section (4) does not apply", "half_no_limit": "donations deductible at half, to which sub-section (4) does not apply",
          "full_with_limit": "donations deductible in full, but counted for sub-section (4)", "half_with_limit": "donations deductible at half and counted for sub-section (4)"}, "deduction in rupees", _donations, S),
    Rule("agniveer", "Both", "Agniveer Corpus Fund", f"{RESIDENT} The person is in the Agnipath Scheme. They pay 30% of their pay into the Agniveer Corpus Fund and the Central Government puts in the same amount, which is also counted as salary. How much is deductible under section 80CCH in all?",
         REGIME | {"pay": "pay for the year before the Government's contribution, a multiple of 1,000"}, "deduction in rupees", _agniveer, S),
    Rule("regime_deductions", "Both", "Which deductions each regime allows", f"{RESIDENT} The person works for a private company, gets no house rent allowance and meets every condition of the section named. Is a deduction under it allowed? Give one case for each section in each regime.",
         REGIME | {"section": ", ".join(CLAIMS) + " (section 80CCD(2) is the employer's contribution)"}, "true or false", _kept, "s.115BAC(2)(i)"),
    Rule("royalties", "ITR-2", "Royalty on books and patents", f"{OLD} The person wrote a book of literature and holds a patent registered in India, and gets royalties on both that qualify in full under sections 80QQB and 80RRB. Section 115BBF is not opted for. Other income is Rs 5,00,000 of interest. How much is deductible under the two sections together?",
         {"filed_on": "date of the first return, YYYY-MM-DD, in 2026", "book_royalty": "royalty on the book, in rupees", "patent_royalty": "royalty on the patent, in rupees"}, "deduction in rupees", _royalty, "s.80QQB, 80RRB, 80AC"),
]
