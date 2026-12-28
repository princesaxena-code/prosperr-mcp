"""Salary, houses and other sources."""
from prosperr.common import RULES
from prosperr.engine import compute_itr2
from prosperr.itr2.models import Itr2Taxpayer

from .base import ORDINARY, PERSON, REGIME, RESIDENT, SOLD, Rule, interest, itr1, itr2

S = RULES["sources"]
EMPLOYER = "central_government, state_government, psu (a company owned by the Government) or other (a private company)"


def _salary(regime, employer, gross_salary, basic, entertainment_allowance, professional_tax):
    pay = dict(employer_category=employer, gross_salary=gross_salary, basic_plus_da=basic, entertainment_allowance=entertainment_allowance, professional_tax=professional_tax)
    return itr2(regime, salaries=[pay])["salary"]["income_from_salary"]


def _hra(regime, city, basic_and_da, hra_received, rent_paid):
    pay = dict(gross_salary=basic_and_da + hra_received, basic_plus_da=basic_and_da, hra_received=hra_received, rent_paid=rent_paid,
               metro=city in ("Mumbai", "Delhi", "Kolkata", "Chennai"))
    return itr2(regime, salaries=[pay])["salary"]["hra_exemption"]


def _retirement(kind, amount, exempt_in_earlier_years):
    pay = {kind: amount}
    if kind != "voluntary_retirement":
        pay[f"{kind}_exempt_earlier"] = exempt_in_earlier_years
    job = dict(gross_salary=amount + 1000000, exempt_allowances_both_regimes=amount, retirement_pay=pay)
    return itr2("new", salaries=[job])["salary"]["other_exempt_allowances"]


def _let_out(regime, use, annual_rent, rent_not_recovered, municipal_taxes_paid, loan_interest, old_rent_received):
    house = dict(kind=use, annual_rent=annual_rent, unrealised_rent=rent_not_recovered, municipal_taxes_paid=municipal_taxes_paid, loan_interest=loan_interest,
                 arrears_of_rent_received=old_rent_received)
    return itr2(regime, house_properties=[house], **interest(5000000))["income_from_house_property"]


def _own_use_houses(houses):
    return compute_itr2(Itr2Taxpayer(**PERSON, house_properties=[dict(kind="self_occupied")] * houses))["eligible"]


def _family_pension(regime, family_pension):
    return itr1(regime, other_sources={"family_pension": family_pension})["other_sources"]["family_pension_deduction"]


def _dividend(dividend, loan_interest, other_expenses):
    r = itr2("new", other_sources=dict(dividend=dividend, interest_paid_to_earn_dividend=loan_interest))
    return r["other_sources"]["income_from_other_sources"]


def _gifts(money, jewellery_value, jewellery_paid, land_value, land_paid):
    gifts = [dict(kind="money", value=money), dict(kind="other_property", value=jewellery_value, paid=jewellery_paid), dict(kind="land_or_building", value=land_value, paid=land_paid)]
    return itr2("new", other_sources={"gifts": [g for g in gifts if g["value"]]})["other_sources"].get("gifts", 0)


def _compensation_interest(interest_on_compensation, legal_fees):
    return itr2("new", other_sources={"compensation_interest": interest_on_compensation})["other_sources"]["income_from_other_sources"]


def _policy(received, premiums_paid):
    return itr2("new", other_sources={"insurance_payouts": [dict(received=received, premiums_paid=premiums_paid)]})["other_sources"].get("insurance_payouts", 0)


def _trust(repaid_in_all, issue_price, taxed_earlier):
    trust = dict(repaid_so_far=repaid_in_all, issue_price=issue_price, taxed_earlier=taxed_earlier)
    return itr2("new", other_sources={"trust_repayments": [trust]})["other_sources"].get("trust_repayments", 0)


def _buyback(asked, received, cost):
    r = itr2("new", sales=[dict(kind="listed_equity", bought_back=True, sale_price=received, cost=cost, bought_on="2020-01-01", sold_on=SOLD)])
    return r["other_sources"].get("buyback_dividend", 0) if asked == "dividend" else sum(r["capital_gains"]["by_rate"].values())


INCOME = [
    Rule("salary", "Both", "Deductions from salary", f"{RESIDENT} All the pay is taxable under section 17. What is the income under the head salaries, after the deductions of section 16?",
         REGIME | {"employer": EMPLOYER, "gross_salary": "all the pay of the year, including the entertainment allowance", "basic": "basic pay for the year, without any allowance",
                   "entertainment_allowance": "allowance for the year, part of gross_salary", "professional_tax": "tax on employment paid in the year"},
         "income from salary, in rupees", _salary, f"{S['old']}; {S['deductions']}"),
    Rule("hra", "Both", "House rent allowance", f"{RESIDENT} The person lives in a rented home for the whole year and gets a house rent allowance for it from the employer. How much of the allowance is exempt?",
         REGIME | {"city": "the city of the home: Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune or Jaipur", "basic_and_da": "basic pay and dearness allowance for the year (it counts for retirement benefits)",
                   "hra_received": "house rent allowance for the year", "rent_paid": "rent for the year"}, "exempt allowance in rupees", _hra, S["deductions"]),
    Rule("retirement_limits", "Both", "Limits on tax-free retirement payments", f"{ORDINARY} A private company paid the person one of these amounts in the year. For gratuity (no Payment of Gratuity Act) and "
         "leave encashment on retirement, `amount` is already the least of every measure in the section other than the limit in rupees that the Government notified. For voluntary retirement the scheme meets every "
         "condition and nothing was exempt before. How much is exempt?", {"kind": "gratuity, leave_encashment or voluntary_retirement", "amount": "as said in the question",
         "exempt_in_earlier_years": "what was exempt under the same clause in earlier years; 0 for voluntary_retirement"}, "exempt amount in rupees", _retirement, S["retirement_exempt_limits"]),
    Rule("house_income", "Both", "Income from a house", f"{RESIDENT} The person owns one house. What is the income under the head house property, before any set-off? Interest is on a loan of 2015 to buy it, bought in time.",
         REGIME | {"use": "let_out (all year) or self_occupied", "annual_rent": "rent for the year, not less than what the house might reasonably fetch; 0 for self_occupied",
                   "rent_not_recovered": "part of annual_rent that could not be recovered; every condition for leaving it out is met", "municipal_taxes_paid": "paid by the owner in the year; 0 for self_occupied",
                   "loan_interest": "interest for the year", "old_rent_received": "arrears of rent of earlier years received this year"},
         "income in rupees, negative for a loss", _let_out, S["house_property"]),
    Rule("own_use_houses", "Both", "Number of houses with a nil value", f"{RESIDENT} The person owns some houses, uses them all as their own home and rents out none. Can the annual value of every one of them be taken as nil?",
         {"houses": "number of houses, 1 to 5 (five cases are enough)"}, "true or false", _own_use_houses, S["max_self_occupied_houses"]),
    Rule("family_pension", "Both", "Deduction from family pension", f"{RESIDENT} The person gets a family pension after the death of a parent, a Government employee. How much is deducted from it?",
         REGIME | {"family_pension": "pension for the year, in rupees"}, "deduction in rupees", _family_pension, S["new"]),
    Rule("dividend_costs", "ITR-2", "Costs set against dividends", f"{ORDINARY} The person got dividends from Indian companies and had costs to earn them. How much of the dividend is taxed?",
         {"dividend": "dividend for the year", "loan_interest": "interest on the loan used to buy the shares", "other_expenses": "adviser's fees and other costs of earning the dividend"},
         "taxed amount in rupees", _dividend, S["dividend_interest_percent"]),
    Rule("gifts", "ITR-2", "Gifts and cheap purchases", f"{ORDINARY} In the year the person got money from friends for nothing, bought jewellery from a friend and bought land from a stranger. Nothing is exempt. "
         "How much of all this is income from other sources?", {"money": "all money received for nothing in the year", "jewellery_value": "fair market value of the jewellery; 0 if none", "jewellery_paid": "price paid for it; 0 if it was free",
         "land_value": "value of the land for stamp duty, on the date of the agreement and of the registration; 0 if none", "land_paid": "price paid for it; 0 if it was free"},
         "income in rupees", _gifts, S["gifts"]),
    Rule("compensation_interest", "ITR-2", "Interest on compensation for land", f"{ORDINARY} The person got interest on enhanced compensation for land the Government had acquired. How much of it is taxed, after deductions?",
         {"interest_on_compensation": "interest received in the year, for several years", "legal_fees": "fees paid to get it"}, "taxed amount in rupees", _compensation_interest, "s.56(2)(viii), 57(iv)"),
    Rule("life_insurance", "ITR-2", "Taxable life insurance payout", f"{ORDINARY} A life insurance policy, not a unit linked one, matured in the year. Section 10(10D) does not exempt it. No premium was ever claimed as a deduction and there was "
         "no earlier payout. How much is taxed?", {"received": "amount received, with bonus", "premiums_paid": "all premiums paid on the policy"}, "taxed amount in rupees", _policy, "s.56(2)(xiii), Rule 11UACA"),
    Rule("trust_repayments", "ITR-2", "Money paid back by a business trust", f"{ORDINARY} The person holds units of a business trust, bought when the trust issued them. The trust paid out sums that are not interest, dividend or rent and are not "
         "taxed in any other way. How much is income of this year under section 56(2)(xii)?", {"repaid_in_all": "all such sums on the units, in this and earlier years", "issue_price": "price at which the trust issued the units",
         "taxed_earlier": "part taxed under this clause in earlier years"}, "income in rupees", _trust, S["trust_repayments"]),
    Rule("buyback", "ITR-2", "Shares bought back by the company", f"{ORDINARY} A listed Indian company bought back its shares from the person on 1 August 2025. They were bought in 2020. How is it taxed?",
         {"asked": "dividend (what is taxed as dividend) or capital_gain (the capital gain, negative for a loss)", "received": "amount received", "cost": "price paid for the shares"},
         "the amount asked for, in rupees", _buyback, "s.2(22)(f), 46A"),
]
