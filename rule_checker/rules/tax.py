"""Slabs, rebate, special rates, surcharge and minimum tax."""
from prosperr.common import RULES

from .base import OLD, ORDINARY, REGIME, RESIDENT, Fixed, Rule, born, interest, itr2, sale

S = RULES["sources"]
GAINS = {"short_term_shares": dict(kind="listed_equity", bought_on=Fixed("2025-06-01")), "long_term_shares": dict(kind="listed_equity"), "long_term_gold": dict(kind="other_asset")}


def _gain(kind: str, amount: int) -> dict:
    return sale(**{"price": amount} | GAINS[kind])


def _slabs(regime, age, total_income):
    return itr2(regime, date_of_birth=born(age), **interest(total_income))["tax_at_slab_rates"]


def _payable(income, tax_deducted):
    r = itr2("new", date_of_birth=born(70), tds_tcs=tax_deducted, **interest(income))
    return r["tax_payable"] - r["refund"]


def _rebate_with_gain(regime, interest_income, gain_kind, gain):
    return itr2(regime, sales=[_gain(gain_kind, gain)], **interest(interest_income))["tax_after_rebate"]


def _unused_exemption(regime, resident, interest_income, gain_kind, gain):
    r = itr2(regime, residence="resident" if resident else "non_resident", sales=[_gain(gain_kind, gain)], **interest(interest_income))
    return sum(x["tax"] for x in r["tax_at_special_rates"].values())


def _farm_income(regime, age, other_income, farm_income):
    r = itr2(regime, date_of_birth=born(age), agricultural_income=farm_income, **interest(other_income))
    return max(0, r["tax_at_slab_rates"] - r["relief_on_agricultural_income"])


def _old_surcharge(total_income):
    return itr2("old", **interest(total_income))["surcharge"]


def _surcharge_with(regime, interest_income, other_kind, other_amount):
    facts = dict(other_sources=dict(other=interest_income, dividend=other_amount)) if other_kind == "dividend" else dict(sales=[_gain(other_kind, other_amount)], **interest(interest_income))
    return itr2(regime, **facts)["surcharge"]


def _winnings(kind, winnings, cost_of_playing, interest_income):
    r = itr2("new", other_sources=dict(other=interest_income, flat_rate_income=[dict(kind=kind, amount=winnings)]))
    return r["tax_after_rebate"]


def _unexplained(unexplained_money, interest_income):
    r = itr2("new", other_sources=dict(other=interest_income, flat_rate_income=[dict(kind="unexplained", amount=unexplained_money)]))
    return r["tax_after_rebate"] + r["surcharge"]


def _minimum(interest_income, book_royalty):
    r = itr2("old", other_sources=dict(other=interest_income + book_royalty), deductions=dict(section_80qqb=book_royalty, claim_royalties_despite_minimum_tax=True))
    return r["minimum_tax"]["tax"]


def _minimum_credit(regime, credit_from, credit, interest_income):
    return itr2(regime, minimum_tax_credits=[dict(assessment_year=credit_from, amount=credit)], **interest(interest_income))["minimum_tax_credit_used"]


KINDS = {  # name: (what it is, resident, for a sale its facts)
    "resident_patent_royalty": ("resident inventor's royalty on a patent registered in India, option under section 115BBF used in time", True, "patent"),
    "resident_carbon_credits": ("resident's sale of carbon credits", True, "carbon_credits"),
    "resident_employee_gdr_dividend": ("resident employee's dividend on the employer's Global Depository Receipts, bought in foreign currency (section 115ACA)", True, "gdr_dividend"),
    "dividend": ("dividend from an Indian company", False, "dividend_115A"),
    "dividend_from_ifsc_unit": ("dividend from a unit in an International Financial Services Centre", False, "dividend_ifsc"),
    "interest_on_foreign_currency_loan": ("interest from an Indian concern on money lent in foreign currency, outside sections 194LB, 194LC and 194LD", False, "interest_foreign_currency"),
    "interest_infrastructure_debt_fund": ("interest from an infrastructure debt fund, section 194LB", False, "interest_infrastructure_fund"),
    "interest_foreign_currency_units": ("income from units of a mutual fund bought in foreign currency", False, "units_foreign_currency"),
    "technical_fees": ("fees for technical services from an Indian company, under an agreement approved or in line with policy", False, "royalty_or_technical_fees"),
    "interest_bonds_115ac": ("interest on bonds of an Indian company bought in foreign currency, section 115AC", False, "interest_115AC"),
    "dividend_gdr_115ac": ("dividend on Global Depository Receipts bought in foreign currency, section 115AC", False, "dividend_115AC"),
    "fpi_interest": ("foreign portfolio investor's interest on securities, section 115AD, not covered by section 194LD", False, "fpi_income"),
    "fpi_dividend": ("foreign portfolio investor's dividend, section 115AD", False, "fpi_dividend"),
    "foreign_sportsperson": ("receipts of a sportsperson, not a citizen of India, for playing in India", False, "sportsperson_or_entertainer"),
    "nri_investment_income": ("non-resident Indian's income from foreign exchange assets, Chapter XII-A chosen", False, "nri_investment_income"),
    "nri_long_term_gain": ("non-resident Indian's long-term gain on a foreign exchange asset, Chapter XII-A chosen", False, dict(kind="unlisted_shares", special_section="115E")),
    "fpi_short_term_gain": ("foreign portfolio investor's short-term gain on listed bonds", False, dict(kind="listed_security", special_section="115AD", bought_on=Fixed("2025-06-01"))),
    "fpi_long_term_gain": ("foreign portfolio investor's long-term gain on listed bonds", False, dict(kind="listed_security", special_section="115AD")),
    "gdr_long_term_gain": ("long-term gain on Global Depository Receipts bought in foreign currency, section 115AC", False, dict(kind="unlisted_shares", special_section="115AC")),
    "long_term_gold": ("long-term gain on gold", False, dict(kind="other_asset")),
    "short_term_shares": ("short-term gain on listed shares, securities transaction tax paid", False, dict(kind="listed_equity", bought_on=Fixed("2025-06-01"))),
}


def _flat_rates(income):
    _, resident, how = KINDS[income]
    facts = dict(residence="resident" if resident else "non_resident")
    if isinstance(how, str):
        facts["other_sources"] = dict(other=2000000 if resident else 0, flat_rate_income=[dict(kind=how, amount=1000000)])
    else:
        facts["sales"] = [sale(**{"price": 1000000} | how)]
    return sum(x["tax"] for x in itr2("new", **facts)["tax_at_special_rates"].values())


TAX = [
    Rule("slabs", "Both", "Slab rates", "A resident individual has only interest income. How much income-tax is due at the slab rates, before any rebate under section 87A, surcharge or cess? Cover every slab limit of both regimes and every age group.",
         REGIME | {"age": "age at the end of the year, 18 to 95", "total_income": "total income in rupees, a multiple of 10, up to 50 lakh"}, "income-tax in rupees", _slabs, f"{S['new']}; {S['old']}"),
    Rule("final_amount", "Both", "Cess, rounding and refund", "A resident individual aged 70 has only interest income, is taxed under section 115BAC(1A) (the new regime) and files on time, on 20 July 2026. No advance tax was due or paid. How much is still payable with the return, after rebate, cess, tax deducted and the rounding the Act requires? A refund is negative.",
         {"income": "gross interest for the year in rupees, not rounded, up to 50 lakh", "tax_deducted": "tax deducted at source"}, "amount payable in rupees, negative for a refund", _payable, f"{S['cess_percent']}; s.288A, 288B, 207"),
    Rule("rebate_with_gains", "ITR-2", "Rebate when there are gains at special rates", f"{RESIDENT} Income is interest and one capital gain. How much income-tax is left in all after the rebate in section 87A, before cess? Include tax on the gain. Look closely at which income the income limit of the rebate counts and at the tax the rebate can cover.",
         REGIME | {"interest_income": "interest in rupees, a multiple of 10", "gain_kind": "short_term_shares (section 111A), long_term_shares (section 112A) or long_term_gold (section 112)", "gain": "the gain in rupees, a multiple of 10"},
         "income-tax in rupees after rebate, before cess", _rebate_with_gain, f"{S['new']}; {S['old']}"),
    Rule("unused_exemption", "ITR-2", "Unused basic exemption set against gains", "An individual aged 35 has interest from India and one capital gain in India. How much income-tax is due on the gain itself, before rebate, surcharge and cess?",
         REGIME | {"resident": "true for a resident, false for a non-resident", "interest_income": "interest in rupees, a multiple of 10", "gain_kind": "short_term_shares (section 111A), long_term_shares (section 112A) or long_term_gold (section 112)", "gain": "the gain in rupees, a multiple of 10"},
         "income-tax on the gain, in rupees", _unused_exemption, S["special_rates"]),
    Rule("farm_income", "ITR-2", "Farm income and the rate of tax", "A resident individual has interest and net agricultural income in India. How much income-tax is due before any rebate under section 87A, surcharge or cess?",
         REGIME | {"age": "age at the end of the year", "other_income": "total income, all interest, a multiple of 10, up to 50 lakh", "farm_income": "net agricultural income"}, "income-tax in rupees", _farm_income, S["agricultural_income_limit"]),
    Rule("old_surcharge", "ITR-2", "Surcharge on high incomes, old regime", f"{OLD} All income is ordinary interest, taxed at slab rates. How much surcharge is due after any marginal relief, before cess?",
         {"total_income": "total income in rupees, a multiple of 1,000"}, "surcharge in rupees", _old_surcharge, S["surcharge"]),
    Rule("surcharge_on_gains", "ITR-2", "Surcharge with dividends and gains", f"{RESIDENT} Income is interest and one other income. How much surcharge is due, before cess? Choose total incomes at least 10% above any surcharge limit, so that no marginal relief is due.",
         REGIME | {"interest_income": "interest in rupees", "other_kind": "dividend, short_term_shares (section 111A), long_term_shares (section 112A) or long_term_gold (section 112)", "other_amount": "amount of that income"},
         "surcharge in rupees", _surcharge_with, S["surcharge_limit_on_dividends_and_gains"]),
    Rule("winnings", "ITR-2", "Lottery and online games", f"{ORDINARY} Income is winnings and interest. How much income-tax is left in all after any rebate, before surcharge and cess?",
         {"kind": "lottery or online_games (net winnings under the Rules)", "winnings": "winnings of the year; total income up to 50 lakh", "cost_of_playing": "price of lottery tickets that did not win; 0 for online_games", "interest_income": "interest in rupees"},
         "income-tax in rupees", _winnings, S["special_rates"]),
    Rule("unexplained_money", "ITR-2", "Unexplained money", f"{ORDINARY} The return shows unexplained money taxed under section 115BBE, and interest. How much income-tax with surcharge is due, before cess?",
         {"unexplained_money": "amount in rupees; total income up to 50 lakh", "interest_income": "interest in rupees"}, "income-tax and surcharge in rupees", _unexplained, S["special_rates"]),
    Rule("flat_rates", "ITR-2", "Special rates of tax", "An individual taxed under section 115BAC(1A) has Rs 10,00,000 of the income named. How much income-tax is due on it, before surcharge and cess? It is the only income of a non-resident; a resident also has interest of Rs 20,00,000. "
         "No tax treaty applies and gains arose on 1 August 2025. Give one case for each kind of income.", {"income": "; ".join(f"{name}: {'resident: ' if resident else 'non-resident: '}{what}" for name, (what, resident, _) in KINDS.items())},
         "income-tax in rupees", _flat_rates, S["special_rates"]),
    Rule("minimum_tax", "ITR-2", "Alternate minimum tax", f"{OLD} The person has interest and royalty on a book of literature that qualifies in full under section 80QQB, claims that deduction and has no other. How much is the alternate minimum tax under section 115JC, with surcharge and cess? Give 0 if the Chapter does not apply. Work out the tax "
         "even if ordinary income-tax is higher.", {"interest_income": "interest in rupees, a multiple of 10", "book_royalty": "royalty in rupees, a multiple of 10"}, "alternate minimum tax with surcharge and cess, in rupees", _minimum, S["minimum_tax"]),
    Rule("minimum_tax_credit", "ITR-2", "Credit for minimum tax of earlier years", f"{RESIDENT} The person has unused credit for alternate minimum tax of one earlier year, and now only interest income and no deduction. How much of the credit is used this year?",
         REGIME | {"credit_from": "assessment year of the credit, such as 2015-16, from 2012-13 to 2025-26", "credit": "unused credit in rupees", "interest_income": "total income of this year, all interest, a multiple of 10, up to 50 lakh"},
         "credit used in rupees", _minimum_credit, S["minimum_tax"]),
]
