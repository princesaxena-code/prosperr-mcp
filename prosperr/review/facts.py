"""Facts nobody gave, common to both forms and regimes. Only what can change this person's tax or form is asked."""
from collections.abc import Iterator

from ..common import RULES, after_the_year, in_words, year_in_words, year_number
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
    "has_income_with_tds_in_another_name": "income to show on which tax was deducted in another person's name, such as a minor child's or a joint deposit's",
}
ITR4_FACTS = {"has_other_business": "a business that is not presumptive, such as F&O or share trading, or being a partner in a firm",
              "has_foreign_tax_relief": "relief for tax paid abroad", "has_deferred_esop_tax": "start-up shares with tax put off"}
NOT_ASKED_IN_ITR4 = ("has_business_income", "has_tds_194n_or_deferred_esop_tax")
OTHER_INCOME = {"savings_interest": "savings interest", "deposit_interest": "FD and RD interest", "dividend": "dividends",
                "family_pension": "family pension", "other": "other income, such as interest on a tax refund"}


def questions(case: Case) -> Iterator[Ask]:
    yield from _form(case)
    yield from _income(case)
    yield from _tax_paid(case)
    yield from _details_of_what_was_given(case)


def _form(case: Case) -> Iterator[Ask]:
    t = case.t
    if not_given(t, "income_year"):
        yield Ask("year", f"Is this return for income earned from {year_in_words()}?",
                  "Each year has its own rules, so the wrong year gives the wrong tax. Enter income_year", ["income_year"])
    if not case.is_itr2:
        if not_given(t, "resident_ordinarily"):
            yield Ask("residence", "Has the person lived in India in this and recent years, or was any long time spent abroad?",
                      "The result assumes a resident and ordinarily resident person. Anyone else needs ITR-2", ["resident_ordinarily"])
        facts = {k: v for k, v in (FORM_FACTS | ITR4_FACTS).items() if k not in NOT_ASKED_IN_ITR4} if case.is_itr4 else FORM_FACTS
        if missing := not_given(t, *facts):
            yield Ask("form", f"Yes or no for each, for the year {year_in_words()}: " + "; ".join(facts[m] for m in missing) + "?",
                      f"With any one of these, {'ITR-4' if case.is_itr4 else 'ITR-1'} cannot be used", missing)
        return
    if not_given(t, "residence"):
        yield Ask("residence", f"How many days was the person in India from {year_in_words()}, and in the years before?",
                  "The result assumes a resident. Use residential_status if any time was spent abroad", ["residence"])
    if not case.is_itr3 and not_given(t, "has_business_income"):
        yield Ask("business", "Any business, freelance or professional income, or trading in F&O?", "ITR-2 cannot be used with it",
                  ["has_business_income"])
    missing = not_given(t.disclosures, *([] if case.is_family else ["director_in_company"]), "held_unlisted_shares", "has_foreign_assets")
    if missing:
        yield Ask("disclosures", "Yes or no for each: " + "; ".join({
            "director_in_company": "director of a company", "held_unlisted_shares": "held shares of an unlisted company",
            "has_foreign_assets": f"any asset, bank account, signing authority or employer shares abroad in {year_number() - 1}"}[m] for m in missing) + "?",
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
            what = {"sales": "shares, mutual funds, property, gold or bonds" + (
                "" if RULES["buyback"] == "dividend" else " (also gold bonds redeemed by RBI, unless held since they were issued)"), "crypto_sales": "crypto"}
            yield Ask("sales", f"Was anything sold in the year: {' or '.join(what[m] for m in missing)}?", "Gains are taxed, and losses can be carried forward",
                      missing)
        missing = [*not_given(t.other_sources, "gifts", "flat_rate_income"), *([] if case.is_family else not_given(t, "income_of_others"))]
        if missing:
            what = {"gifts": "gifts above Rs 50,000 from people who are not relatives", "flat_rate_income": "lottery, betting or online game winnings",
                    "income_of_others": "income of a minor child, or from money given to the spouse"}
            yield Ask("special_income", "Any of these: " + "; ".join(what[m] for m in missing) + "?", "They are taxed in this return",
                      [m if m == "income_of_others" else f"other_sources.{m}" for m in missing])
        if missing := not_given(t, "losses_brought_forward", *(["minimum_tax_credits"] if case.old_matters or RULES["minimum_tax"]["credit_in_new_regime"] else [])):
            what = {"losses_brought_forward": "any loss (Schedule CFL)", "minimum_tax_credits": "any minimum tax credit (Schedule AMTC)"}
            yield Ask("losses", f"Did last year's return carry forward {' or '.join(what[m] for m in missing)}?", "It can lower this year's tax", missing)
        if t.other_sources.compensation_interest and RULES["award_for_land_is_exempt"] and not_given(t.other_sources, "compensation_under_2013_act"):
            yield Ask("land_award", "Was the land taken under the Right to Fair Compensation and Transparency in Land Acquisition, Rehabilitation and Resettlement Act, 2013, other than under its section 46?",
                      "The interest and the gain on the land are then exempt (Schedule III, no. 38C)", ["other_sources.compensation_under_2013_act"])
        if not_given(t, "agricultural_income"):
            yield Ask("farm_income", "Any income from farming?", "It is exempt but can raise the tax rate on other income", ["agricultural_income"])
    elif missing := not_given(t, "ltcg_112a", "agricultural_income"):
        what = {"ltcg_112a": "long-term gain on listed shares or equity funds", "agricultural_income": "income from farming"}
        yield Ask("exempt_income", f"Any {' or '.join(what[m] for m in missing)}?", "It must be shown, and above a limit " + ("ITR-4" if case.is_itr4 else "ITR-1") + " cannot be used", missing)


def _tax_paid(case: Case) -> Iterator[Ask]:
    t = case.t
    missing = not_given(t, *(["tds_tcs"] if not (case.is_itr2 and t.tds_details) else []), "advance_tax", "self_assessment_tax")
    if missing:
        what = {"tds_tcs": "TDS and TCS (Form 26AS)", "advance_tax": f"advance tax paid by {in_words(RULES['fy_end'])}, with dates",
                "self_assessment_tax": f"tax paid by challan from {after_the_year()}, with dates"}
        yield Ask("tax_paid", "How much tax was already paid: " + "; ".join(what[m] for m in missing) + "?",
                  "The refund, the balance to pay and the interest all depend on it", missing)
    if (t.filing_date > case.due and not_given(t, "meets_other_filing_condition")
            and case.usable and not any(r.get("fee_234F") for r in case.usable)):
        yield Ask("must_file", "In the year, did the person deposit over Rs 1 crore in current accounts or Rs 50 lakh in savings accounts, or spend "
                  "over Rs 2 lakh on foreign travel or Rs 1 lakh on electricity?", "Then a return was compulsory, and the late fee applies",
                  ["meets_other_filing_condition"])


FORM_16 = {"employer_nps_80ccd2": "the employer's contribution to NPS", "exempt_allowances_both_regimes": "gratuity, leave encashment or other exempt "
           "retirement pay", "professional_tax": "professional tax", "other_exempt_allowances_old_regime_only": "exempt leave travel or other allowances"}


def _details_of_what_was_given(case: Case) -> Iterator[Ask]:
    if sum(s.employer_nps_80ccd2 for s in case.t.salaries) > RULES["employer_funds_limit"] and not case.t.employer_funds:
        yield Ask("employer_funds", "How much did all employers together put into provident fund, NPS and superannuation, and what do the Forms 16 already tax of it?",
                  f"Above {rupees(RULES['employer_funds_limit'])} a year it is salary (s.17(2)(vii))", ["employer_funds"])
    t, limits = case.t, RULES["retirement_exempt_limits"]
    lowest = min(limits.values())
    for i, h in enumerate(t.house_properties, 1):
        if h.kind == "let_out" and (missing := not_given(h, "loan_interest", "municipal_taxes_paid")):
            what = {"loan_interest": "home loan interest", "municipal_taxes_paid": "municipal tax"}
            yield Ask(f"let_out_house:{i}", f"For the house let out at {rupees(h.annual_rent or h.expected_rent)}: how much {' and '.join(what[m] for m in missing)} was paid?",
                      "Both are taken off the rent in either regime", [f"house_properties[{i}].{m}" for m in missing])
    for i, s in enumerate(t.salaries, 1):
        names = ["exempt_allowances_both_regimes"] if s.employer_category == "pensioner" else [*FORM_16] if case.old_matters else [*FORM_16][:2]
        if s.retirement_benefits:
            names = [n for n in names if n != "exempt_allowances_both_regimes"]
        if (missing := not_given(s, *names)) and case.best and case.best["net_tax"]:
            yield Ask(f"form_16:{i}", f"Does the Form 16 for the salary of {rupees(s.gross_salary)} show any of these: {'; '.join(FORM_16[m] for m in missing)}?",
                      "They lower the tax", [f"salaries[{i}].{m}" for m in missing])
        if s.employer_nps_80ccd2 and not s.basic_plus_da:
            yield Ask(f"basic_pay:{i}", "What is the basic pay with dearness allowance?", "The employer's NPS contribution is allowed only up to a percentage of "
                      "it, so nothing was allowed", [f"salaries[{i}].basic_plus_da"])
        unexplained = s.exempt_allowances_both_regimes - (s.retirement_pay.total if s.retirement_pay else 0)
        if unexplained > lowest:
            yield Ask(f"exempt_salary:{i}", f"What makes up the {rupees(unexplained)} of exempt salary: gratuity, leave encashment, commuted pension, "
                      "voluntary retirement or something else? Was any of it exempt in an earlier year too?",
                      f"Each has its own limit, such as {rupees(limits['gratuity'])} for a non-government gratuity. No limit was applied",
                      [f"salaries[{i}].retirement_pay"])
        if not_given(s, "employer_category") and (s.employer_nps_80ccd2 or s.entertainment_allowance or s.retirement_pay or s.retirement_benefits):
            yield Ask(f"employer:{i}", "Is the employer the central or a state government, a public sector company or private?",
                      "The limits for employer NPS and retirement payments differ. The result assumes a private employer",
                      [f"salaries[{i}].employer_category"])
