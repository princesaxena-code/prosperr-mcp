"""Interest, fees, forms, and the later kinds of return."""
from prosperr.common import RULES
from prosperr.engine import compute_itr1, compute_revised_return, compute_updated_return
from prosperr.interest import TaxPosition, interest_and_fee
from prosperr.models import RevisedReturn, UpdatedReturn

from .base import ORDINARY, PERSON, RESIDENT, Fixed, Rule, born, in_this_year, interest, itr2, person, person2

S = RULES["sources"]
PAID = {"paid_10_june": Fixed("2025-06-10"), "paid_10_september": Fixed("2025-09-10"), "paid_10_december": Fixed("2025-12-10"), "paid_10_march": Fixed("2026-03-10")}
ADVANCE = {name: f"advance tax paid on {on}" for name, on in PAID.items()}


def _paid(facts: dict) -> list[dict]:
    return [dict(paid_on=on, amount=facts[name]) for name, on in PAID.items() if facts.get(name)]


def _charges(tax: int, tds: int, filed_on: str = Fixed("2026-07-20"), age: int = 35, advance=(), later=()) -> dict:
    t = person(date_of_birth=born(age), filing_date=filed_on, tds_tcs=tds, advance_tax=list(advance), self_assessment_tax=list(later))
    return interest_and_fee(t, TaxPosition(tax=tax, tax_by_instalment=lambda i: tax, age=age, total_income=3000000, gti=3000000, exemption=400000))


def _late_interest(tax, tax_deducted, advance_paid, filed_on):
    return _charges(tax, tax_deducted, filed_on, 70, [dict(paid_on=Fixed("2026-03-10"), amount=advance_paid)])["interest_234A"]


def _short_advance(tax, tax_deducted, advance_paid, age, filed_on):
    return _charges(tax, tax_deducted, filed_on, age, [dict(paid_on=Fixed("2026-03-10"), amount=advance_paid)])["interest_234B"]


def _instalments(tax, tax_deducted, **paid):
    return _charges(tax, tax_deducted, advance=_paid(paid))["interest_234C"]


def _instalments_with_gain(gain, gain_on, **paid):
    share = dict(kind="listed_equity", bought_on=Fixed("2025-04-02"), sold_on=gain_on, sale_price=gain, cost=0)
    return itr2("new", sales=[share], advance_tax=_paid(paid), **interest(2400000))["interest_234C"]


def _after_payment(tax, paid_before_filing, paid_on, filed_on):
    return _charges(tax, 0, filed_on, later=[dict(paid_on=paid_on, amount=paid_before_filing)])["interest_234B"]


def _who_must_file(age, gross_total_income, tax_deducted):
    return itr2("new", date_of_birth=born(age), filing_date=Fixed("2026-10-10"), tds_tcs=tax_deducted, **interest(gross_total_income))["fee_234F"]


FACTS = {
    "nothing_else": {}, "two_houses": dict(house_properties=[dict(kind="self_occupied")] * 2), "three_houses": dict(house_properties=[dict(kind="self_occupied")] * 2 + [dict(kind="let_out", annual_rent=100000)]),
    "farm_income_5000": dict(agricultural_income=5000), "farm_income_5001": dict(agricultural_income=5001), "lottery": dict(has_lottery_or_other_special_rate_income=True), "director": dict(is_company_director=True),
    "unlisted_shares": dict(held_unlisted_shares=True), "foreign_bank_account": dict(has_foreign_assets_or_income=True), "not_ordinarily_resident": dict(resident_ordinarily=False),
    "earlier_loss": dict(has_brought_forward_loss=True), "long_term_shares_125000": dict(ltcg_112a=125000), "long_term_shares_125001": dict(ltcg_112a=125001), "short_term_shares": dict(has_other_capital_gains_or_losses=True),
    "business": dict(has_business_income=True), "cash_withdrawal_tax": dict(has_tds_194n_or_deferred_esop_tax=True), "deferred_share_tax": dict(has_tds_194n_or_deferred_esop_tax=True), "goa_couple": dict(has_section_5a_or_89a_income=True),
}


def _itr1_facts(fact):
    return compute_itr1(person(salaries=[dict(gross_salary=1000000)], **FACTS[fact]))["eligible"]


def _old_regime(kind, original_regime, filed_on):
    if kind == "first":
        return itr2("old", filing_date=filed_on, **interest(1000000))["usable"]
    t = person2(**interest(1000000))
    return compute_revised_return(t, RevisedReturn(filing_date=filed_on, original_regime=original_regime))["old_regime"]["usable"]


def _revised_fee(filed_on, total_income):
    t = person2(**interest(total_income))
    return compute_revised_return(t, RevisedReturn(filing_date=filed_on, original_regime="new"))["new_regime"]["fee_234I"]


def _net(income: int) -> int:
    return itr2("new", date_of_birth=born(70), **interest(income))["net_tax"]


def _updated(filed_on: str, earlier_income: int, income: int, **more) -> dict:
    """The earlier return was filed on time and its tax was all deducted at source."""
    before = _net(earlier_income)
    t = person2(date_of_birth=born(70), tds_tcs=before, **interest(income))
    return compute_updated_return(t, UpdatedReturn(**in_this_year(dict(filing_date=filed_on, earlier_return=dict(filing_date=PERSON["filing_date"], regime="new", net_tax=before)) | more)))


def _additional_tax(filed_on, in_reply_to_section_148_notice):
    more = {"notice_148_reply_by": filed_on} if in_reply_to_section_148_notice else {}
    r = _updated(filed_on, 2000000, 2500000, **more)
    return r["computation"]["additional_tax_percent"] if r["eligible"] else 0


BARS = {"none": {}, "survey_under_133A": dict(search_survey_or_seizure=True), "reassessment_pending": dict(assessment_pending_or_completed=True), "updated_before": dict(updated_return_already_filed=True),
        "prosecution_started": dict(information_received_or_prosecution=True), "treaty_information_told": dict(information_received_or_prosecution=True)}


def _updated_allowed(earlier_income, correct_income, fact):
    return _updated(Fixed("2027-06-10"), earlier_income, correct_income, **BARS[fact])["eligible"]


RETURNS = [
    Rule("late_interest", "Both", "Interest for filing late", "A resident individual aged 70 without business income files the first return for the year. How much interest is due under section 234A? Nothing was paid after 31 March 2026 and before filing.",
         {"tax": "tax on total income after rebate, with cess", "tax_deducted": "tax deducted at source", "advance_paid": "advance tax paid in March 2026", "filed_on": "date of filing, YYYY-MM-DD, from 2026-06-01 to 2026-12-31"}, "interest in rupees", _late_interest, "s.234A, Rule 119A"),
    Rule("advance_tax_interest", "Both", "Interest for too little advance tax", "A resident individual without business income files the first return. How much interest is due under section 234B? Nothing was paid after 31 March 2026 and before filing, and tax is determined under section 143(1) on the date of filing.",
         {"tax": "tax on total income after rebate, with cess", "tax_deducted": "tax deducted at source", "advance_paid": "advance tax paid in March 2026", "age": "age at the end of the year, 35 or 70", "filed_on": "date of filing, YYYY-MM-DD, from 2026-06-01 to 2026-12-31"},
         "interest in rupees", _short_advance, S["advance_tax"]),
    Rule("interest_after_payment", "Both", "Interest after a payment before filing", f"{RESIDENT} There is no business income, no tax was deducted and no advance tax was paid. Interest under section 234C is also due for the four instalments. One self-assessment payment was made before the return. How much interest is due under section 234B?",
         {"tax": "tax on total income after rebate, with cess", "paid_before_filing": "the self-assessment payment; section 140A says what it is first used for", "paid_on": "its date, YYYY-MM-DD, from 2026-04-01 to 2026-07-31", "filed_on": "date of filing, not before paid_on and by 2026-07-31"},
         "interest in rupees under section 234B", _after_payment, S["advance_tax"]),
    Rule("instalments", "Both", "Interest for late instalments", f"{RESIDENT} There is no business income, and no income of a kind that could not be foreseen. The return is filed on time. How much interest is due under section 234C?",
         {"tax": "tax on total income after rebate, with cess", "tax_deducted": "tax deducted at source"} | ADVANCE, "interest in rupees", _instalments, S["advance_tax"]),
    Rule("instalments_with_gain", "ITR-2", "Late instalments when a gain comes in the year", f"{ORDINARY} Income is interest of Rs 24,00,000 and a short-term gain under section 111A. No tax was deducted. How much interest is due under section 234C?",
         {"gain": "the gain in rupees, up to 20 lakh", "gain_on": "date the gain arose, YYYY-MM-DD, from 2025-04-10 to 2026-03-31"} | ADVANCE, "interest in rupees", _instalments_with_gain, S["advance_tax"]),
    Rule("who_must_file", "Both", "Who pays the late fee", "A resident individual without business income, all income being interest, is taxed under section 115BAC(1A) and files the first return on 10 October 2026. No one else asked for a return. What fee is due under section 234F? Look at who must file under section 139(1), its provisos and the Rules made under them.",
         {"age": "age at the end of the year, not a year in which 60 is reached", "gross_total_income": "gross total income, equal to total income, a multiple of 10", "tax_deducted": "tax deducted at source in the year"}, "fee in rupees", _who_must_file, f"{S['late_fee']}; {S['must_file_tds_tcs']}"),
    Rule("itr1_facts", "ITR-1", "Who can use ITR-1", "A resident individual has a salary of Rs 10,00,000 and the one more fact named. Do the Income-tax Rules let them use Form ITR-1? Give one case for each fact.",
         {"fact": "nothing_else; two_houses, three_houses (owned, income of each to be reported); farm_income_5000, farm_income_5001 (rupees of agricultural income); lottery (winnings); director (of a company); unlisted_shares (held equity shares of an unlisted company); foreign_bank_account; "
          "not_ordinarily_resident (resident, but not ordinarily resident); earlier_loss (a house loss brought forward); long_term_shares_125000, long_term_shares_125001 (long-term gain under section 112A in rupees); short_term_shares (a short-term gain); business (income from one); "
          "cash_withdrawal_tax (tax deducted under section 194N); deferred_share_tax (tax on start-up shares deferred under section 191(2)); goa_couple (income shared under section 5A)"}, "true if ITR-1 is allowed, otherwise false", _itr1_facts, "Rule 12(1)(a)"),
    Rule("old_regime_date", "Both", "When the old regime can still be chosen", f"{RESIDENT} There is no business income. Can the old regime be used in this return?",
         {"kind": "first (the first return) or revised (the first return was filed on 20 July 2026)", "original_regime": "regime of the first return, new or old; for `first` write old", "filed_on": "date of this return, YYYY-MM-DD, from 2026-06-01 to 2026-12-31, for `revised` after 2026-07-20"},
         "true or false", _old_regime, "s.115BAC(6)"),
    Rule("revised_fee", "Both", "Fee for revising a return", f"{ORDINARY} The first return was filed on 20 July 2026. What fee is due under section 234-I on a revised return for assessment year 2026-27? Say in `notes` whether the section, read word by word, can apply at all, and what the validation rules do.",
         {"filed_on": "date of the revised return, YYYY-MM-DD, from 2026-08-01 to 2027-03-31", "total_income": "total income in rupees, a multiple of 10"}, "fee in rupees", _revised_fee, S["revised_return"]),
    Rule("additional_tax", "Both", "Additional tax on an updated return", "A person aged 70 filed on time and now files an updated return for assessment year 2026-27 that shows more income and tax. What is the percentage of additional income-tax under section 140B(3)? Give 0 if an updated return cannot be filed on that date.",
         {"filed_on": "date of the updated return, YYYY-MM-DD, from 2027-04-01 to 2031-12-31", "in_reply_to_section_148_notice": "true if it is filed in reply to a notice under section 148, within its time"}, "per cent, a whole number", _additional_tax, S["updated_return"]),
    Rule("updated_allowed", "Both", "Who can file an updated return", "A resident individual aged 70 with only interest income, taxed under section 115BAC(1A), filed on time for assessment year 2026-27. All tax in that return was covered by tax deducted, with no refund. Can they file an updated return on 10 June 2027?",
         {"earlier_income": "total income in that return", "correct_income": "correct total income", "fact": "one more fact about the year: none, survey_under_133A (made of this person; not under sub-section (2A)), reassessment_pending, updated_before (an updated return was filed before), prosecution_started (under Chapter XXII, for the year) or "
          "treaty_information_told (information under a section 90 agreement was communicated to the person)"}, "true or false", _updated_allowed, S["updated_return"]),
]
