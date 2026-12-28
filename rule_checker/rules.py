"""The rules to check. The agent sees `question`, `inputs` and `output`, so none of them may give away our reading of the law, such as a limit.
`run` gives the engine's result for one case. `ours` is the source we noted for the rule; only the report shows it."""
from collections.abc import Callable
from typing import NamedTuple

from prosperr.common import RULES
from prosperr.engine import compute_itr1, compute_itr2, residential_status
from prosperr.itr2.models import Itr2Taxpayer
from prosperr.itr2.residence import Stay
from prosperr.models import Taxpayer

PERSON = dict(date_of_birth="1990-06-15", filing_date="2026-07-20")
SOLD = "2025-08-01"


class Rule(NamedTuple):
    id: str
    form: str
    name: str
    question: str
    inputs: dict[str, str]
    output: str
    run: Callable[..., object]
    ours: str


def _itr1(regime: str, **facts) -> dict:
    return compute_itr1(Taxpayer(**PERSON | facts))[f"{regime}_regime"]


def _itr2(**facts) -> dict:
    return compute_itr2(Itr2Taxpayer(**PERSON | facts))["new_regime"]


def _interest(amount: int) -> dict:
    return {"other_sources": {"other": amount}}


def _rebate(total_income):
    return _itr1("new", **_interest(total_income))["tax_after_rebate"]


def _house_interest(interest_purchase, interest_repairs):
    houses = [dict(kind="self_occupied", loan_interest=interest_purchase), dict(kind="self_occupied", loan_interest=interest_repairs, repairs_or_pre_1999_loan=True)]
    return -_itr1("old", house_properties=houses, **_interest(2000000))["income_from_house_property"]


def _rent(rent_paid, months, income):
    r = _itr1("old", deductions=dict(rent_paid_80gg=rent_paid, rent_months_80gg=months), **_interest(income))
    return r["deductions_chapter_via"].get("80GG", 0)


def _itr1_allowed(other_income, gain_112a):
    return _itr1("new", ltcg_112a=gain_112a, **_interest(other_income))["usable"]


def _late_fee(filed_on, total_income):
    return _itr1("new", filing_date=filed_on, **_interest(total_income))["fee_234F"]


def _share_tax(other_income, gain):
    r = _itr2(sales=[dict(kind="listed_equity", sale_price=gain, cost=0, bought_on="2020-01-01", sold_on=SOLD)], **_interest(other_income))
    return r["tax_at_special_rates"]["long_term_112A"]["tax"]


def _old_shares(bought_on, sale_price, cost, value_31_jan_2018):
    share = dict(kind="listed_equity", sale_price=sale_price, cost=cost, bought_on=bought_on, sold_on=SOLD, fair_value_2018=value_31_jan_2018)
    return _itr2(sales=[share], **_interest(2000000))["capital_gains"]["by_rate"].get("long_term_112A", 0)


def _bonds(gain, sold_on, bonds_on, invested):
    land = dict(kind="land_or_building", sale_price=gain, cost=0, bought_on="2010-05-01", sold_on=sold_on, reinvestments=[dict(section="54EC", spent=invested, bought_on=bonds_on)])
    return gain - _itr2(sales=[land], **_interest(2000000))["capital_gains"]["by_rate"].get("long_term_112", 0)


def _surcharge(total_income):
    return _itr2(**_interest(total_income))["surcharge"]


def _residence(**facts):
    return residential_status(Stay(**facts))["residence"]


ORDINARY = "The person is a resident individual aged 35, taxed under section 115BAC(1A) (the new regime)."
OLD = "The person is a resident individual aged 35 who has opted out of section 115BAC(1A) (the old regime)."

RULES_TO_CHECK = [
    Rule("rebate", "ITR-1", "Rebate for smaller incomes, new regime", f"{ORDINARY} All income is ordinary interest, taxed at slab rates. How much income-tax is left after "
         "the rebate for smaller incomes in section 87A, before cess?", {"total_income": "total income in rupees, a multiple of 10, up to 50 lakh"},
         "income-tax in rupees after the rebate, before cess", _rebate, RULES["sources"]["new"]),
    Rule("house_interest", "ITR-1", "Loan interest on a home lived in, old regime", f"{OLD} The person owns two houses, lives in both and rents out neither. The first has a loan "
         "taken in 2015 to buy it, and the purchase was completed in time. The second has a loan taken in 2016 for repairs. How much interest is deductible in all under "
         "the head house property?", {"interest_purchase": "interest for the year on the loan to buy the first house", "interest_repairs": "interest for the year on the repair loan"},
         "total interest deductible, in rupees", _house_interest, RULES["sources"]["house_property"]),
    Rule("rent_without_hra", "ITR-1", "Deduction for rent when there is no HRA", f"{OLD} The person gets no house rent allowance, meets every other condition of section 80GG and has no other "
         "deduction. How much is deductible for rent? The person lived in the rented home only in the months for which rent was paid.",
         {"rent_paid": "rent paid in the year", "months": "number of months for which it was paid, 1 to 12", "income": "total income before this deduction, a multiple of 1,000"},
         "deduction in rupees", _rent, RULES["sources"]["deductions"]),
    Rule("itr1_income_limit", "ITR-1", "Income limit of ITR-1", f"{ORDINARY} Income is only interest and a long-term gain on listed shares under section 112A. Nothing else rules out Form ITR-1. "
         "Does the income limit of the form allow ITR-1? The Income-tax Rules decide this. Say in `notes` if the CBDT's validation rules put it differently.",
         {"other_income": "interest in rupees, a multiple of 10", "gain_112a": "the long-term gain, up to 1,25,000, a multiple of 10"}, "true if ITR-1 is allowed, otherwise false",
         _itr1_allowed, RULES["sources"]["itr1_income_limit"]),
    Rule("late_fee", "ITR-1", "Fee for filing late", f"{ORDINARY} There is no business income and no audit, and no other condition of section 139(1) makes a return compulsory. What fee is payable under "
         "section 234F on the first return for the year?", {"filed_on": "date of filing, YYYY-MM-DD, from 2026-06-01 to 2026-12-31", "total_income": "total income in rupees, a multiple of 10, up to 50 lakh"},
         "fee in rupees", _late_fee, RULES["sources"]["late_fee"]),
    Rule("share_gains", "ITR-2", "Tax on long-term gains on listed shares", f"{ORDINARY} Listed shares bought in 2020 were sold on 1 August 2025 with securities transaction tax paid. The only other income is interest. "
         "How much income-tax is due on the gain itself, before surcharge and cess?", {"other_income": "interest in rupees, a multiple of 10, up to 40 lakh", "gain": "the long-term gain in rupees"},
         "income-tax on the gain, in rupees", _share_tax, RULES["sources"]["special_rates"]),
    Rule("old_shares", "ITR-2", "Cost of shares bought long ago", "Listed shares, on which section 112A applies, were sold on 1 August 2025 by a resident. They were also listed on 31 January 2018. "
         "What is the long-term gain or loss?", {"bought_on": "date of purchase, YYYY-MM-DD, from 2005 to 2023", "sale_price": "sale price in rupees", "cost": "price paid in rupees",
         "value_31_jan_2018": "their fair market value on 31 January 2018, in rupees"}, "gain in rupees, negative for a loss", _old_shares, RULES["sources"]["capital_gains"]),
    Rule("bonds", "ITR-2", "Exemption for putting a land gain into bonds", "A resident sold land held since 2010 and put money into bonds specified under section 54EC, once. No other such bonds were ever bought. "
         "How much of the gain is exempt?", {"gain": "long-term gain on the land, in rupees", "sold_on": "date of sale, YYYY-MM-DD, from 2025-04-01 to 2026-03-31",
         "bonds_on": "date the money went into the bonds, YYYY-MM-DD", "invested": "amount put into the bonds"}, "exempt gain in rupees", _bonds, RULES["sources"]["capital_gains"]),
    Rule("surcharge", "ITR-2", "Surcharge on high incomes, new regime", f"{ORDINARY} All income is ordinary interest, taxed at slab rates. How much surcharge is due after any marginal relief, before cess?",
         {"total_income": "total income in rupees, a multiple of 1,000"}, "surcharge in rupees", _surcharge, RULES["sources"]["surcharge"]),
    Rule("residence", "ITR-2", "Residential status", "What is an individual's residential status for the year 1 April 2025 to 31 March 2026?", {
         "days_this_year": "days in India in the year", "days_in_last_4_years": "days in India in the four years before it", "days_in_last_7_years": "days in India in the seven years before it, including those four",
         "non_resident_years_in_last_10": "in how many of the ten years before it the person was a non-resident", "nationality": "citizen, indian_origin (a person of Indian origin who is not a citizen) or other",
         "left_for_work_abroad": "true if the person left India in the year for a job abroad (citizens only)", "lives_abroad_and_visited": "true if the person lives outside India and came on visits",
         "income_except_foreign": "total income of the year other than income from foreign sources, in rupees", "taxed_in_another_country": "true if liable to tax in another country because of domicile, residence or a similar link"},
         "resident (also ordinarily resident), not_ordinarily_resident or non_resident", _residence, RULES["sources"]["residence"]),
]
BY_ID = {r.id: r for r in RULES_TO_CHECK}
