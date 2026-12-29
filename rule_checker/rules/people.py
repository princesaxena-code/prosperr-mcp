"""Non-residents, families, shared income and foreign income."""
from prosperr.common import RULES

from .base import ORDINARY, REGIME, RESIDENT, Rule, born, interest, itr2

S = RULES["sources"]
WHO = {"resident": {}, "non_resident": dict(residence="non_resident"), "family": dict(status="huf")}


def _who_can_claim(who, benefit):
    d = {"80C": dict(section_80c=50000), "80D": dict(section_80d_self_family=20000), "80DD": dict(section_80dd="disability", section_80dd_spent=20000), "80DDB": dict(section_80ddb=30000), "80E": dict(section_80e=50000),
         "80G": dict(donations_80g_100_no_limit=50000), "80TTA": {}, "80U": dict(section_80u="disability"), "80CCD(1B)": dict(section_80ccd1b=50000)}
    facts = WHO[who] | dict(other_sources=dict(other=300000 if benefit == "87A" else 1000000, savings_interest=5000 if benefit == "80TTA" else 0), deductions=d.get(benefit, {}))
    if benefit in ("80TTB", "higher_exemption"):
        facts |= dict(date_of_birth=born(70), other_sources=dict(other=1000000, deposit_interest=40000))
    r = itr2("old", **facts)
    if benefit == "87A":
        return r["rebate_87A"] > 0
    if benefit == "higher_exemption":
        return r["tax_at_slab_rates"] < itr2("old", **facts | dict(date_of_birth=born(35)))["tax_at_slab_rates"] if who != "family" else False
    if benefit == "80TTB":
        return r["deductions_chapter_via"].get("80TTB", 0) > 0
    return r["deductions_chapter_via"]["total_allowed"] > 0


def _minor(regime, first_child, second_child):
    children = [dict(whose="minor_child", other_sources=x) for x in (first_child, second_child) if x]
    return itr2(regime, income_of_others=children)["other_sources"]["income_from_other_sources"]


def _goa(own_salary, own_interest, own_rent, spouse_interest, spouse_rent):
    houses = [dict(kind="let_out", annual_rent=own_rent)] if own_rent else []
    return itr2("new", salaries=[dict(gross_salary=own_salary)], house_properties=houses, other_sources=dict(other=own_interest),
                spouse_income_5a=dict(other_sources=spouse_interest, house_property=spouse_rent * 70 // 100))["total_income"]


def _treaty(interest_income, treaty_rate, certificate):
    item = dict(kind="interest", amount=interest_income, treaty=dict(rate_percent=treaty_rate, has_residency_certificate=certificate))
    r = itr2("new", residence="non_resident", other_sources=dict(treaty_income=[item]))
    return r["tax_after_rebate"]


def _foreign_tax(indian_income, foreign_income, foreign_tax, treaty):
    r = itr2("new", foreign_income=[dict(country="X", income=foreign_income, tax_paid=foreign_tax, treaty_country=treaty)], **interest(indian_income + foreign_income))
    return r["relief_90"] + r["relief_91"]


def _dividend_abroad(dividend, loan_interest, age):
    r = itr2("new", residence="non_resident", date_of_birth=born(age), other_sources=dict(dividend=dividend, interest_paid_to_earn_dividend=loan_interest))
    return r["tax_after_rebate"]


def _assets(total_income):
    return any("Schedule AL" in x for x in itr2("new", **interest(total_income))["schedules_to_fill"])


PEOPLE = [
    Rule("who_can_claim", "ITR-2", "What non-residents and families can claim", "Someone who opted out of section 115BAC(1A) (the old regime) has only interest from India and meets every condition of the provision named, other than those about who they are. Is the benefit open to them? Give a case for each benefit for a non-resident and for a family, and a few for a resident.",
         {"who": "resident (individual), non_resident (individual, citizen of India) or family (resident Hindu undivided family)", "benefit": "80C, 80CCD(1B), 80D, 80DD, 80DDB, 80E, 80G, 80TTA, 80TTB (aged 70), 80U, 87A (total income Rs 3,00,000) or higher_exemption (the larger basic exemption for people of 70)"},
         "true or false", _who_can_claim, "s.80C to 80U, 87A; FA 2026 First Schedule Part I-A Paragraph A"),
    Rule("minor_children", "ITR-2", "Income of minor children", f"{RESIDENT} The person's income is higher than the spouse's, and they have two minor children with bank interest from gifts. How much of the children's income is taxed in the person's hands?",
         REGIME | {"first_child": "interest of the first child in the year", "second_child": "interest of the second child"}, "amount in rupees", _minor, S["minor_child_exemption"]),
    Rule("goa_couple", "ITR-2", "Income shared by a couple in Goa", "Both spouses are governed by the system of community of property in the Portuguese Civil Code. This spouse is a resident aged 35, taxed under section 115BAC(1A). What is this spouse's total income, after the standard deduction and rounding?",
         {"own_salary": "this spouse's gross salary; choose Rs 1,00,000 or more", "own_interest": "this spouse's interest", "own_rent": "annual rent of this spouse's house, let out all year, no taxes or loan", "spouse_interest": "the other spouse's interest", "spouse_rent": "annual rent of the other spouse's house, let out all year; the other spouse has no salary"},
         "total income in rupees", _goa, "s.5A"),
    Rule("treaty_rate", "ITR-2", "Tax treaty rate on bank interest", "A non-resident individual aged 35, taxed under section 115BAC(1A), has only interest on an ordinary rupee deposit in India. A tax treaty limits Indian tax on it. How much income-tax is due before cess?",
         {"interest_income": "interest in rupees, a multiple of 10, up to 50 lakh", "treaty_rate": "highest rate the treaty allows, a whole per cent", "certificate": "true if the person has a tax residency certificate of the other country"}, "income-tax in rupees", _treaty, S["treaties"]),
    Rule("foreign_tax_credit", "ITR-2", "Relief for tax paid abroad", f"{ORDINARY} The person is ordinarily resident and has interest from India and interest from another country, where tax was also paid. How much relief from Indian tax is due? Form 67 was filed in time and the foreign tax is not above any treaty rate.",
         {"indian_income": "interest from India, a multiple of 10", "foreign_income": "interest from abroad before foreign tax, in rupees, a multiple of 10; total up to 50 lakh", "foreign_tax": "tax paid abroad, in rupees", "treaty": "true if India has a tax treaty with the country, false if not"},
         "relief in rupees", _foreign_tax, "s.90, 91, Rule 128"),
    Rule("non_resident_dividend", "ITR-2", "Dividend of a non-resident", "A non-resident individual, taxed under section 115BAC(1A), has only dividend from Indian companies. No treaty applies. How much income-tax is due before surcharge and cess?",
         {"dividend": "dividend for the year, up to 50 lakh", "loan_interest": "interest on the loan used to buy the shares", "age": "the person's age"}, "income-tax in rupees", _dividend_abroad, S["special_rates"]),
    Rule("assets_schedule", "ITR-2", "When assets must be listed", f"{ORDINARY} All income is interest and the return is ITR-2. Do the CBDT's validation rules for ITR-2 ask for the schedule of assets and liabilities (Schedule AL)?",
         {"total_income": "total income in rupees, a multiple of 10"}, "true or false", _assets, S["assets_disclosed_above"]),
]
