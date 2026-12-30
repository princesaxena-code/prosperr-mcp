"""Business and professional income: ITR-3 and ITR-4."""
from prosperr.common import RULES, round10
from prosperr.engine import compute_itr3, compute_itr4
from prosperr.itr3.models import Itr3Taxpayer
from prosperr.itr4 import must_file_for_receipts
from prosperr.itr4_models import Itr4Taxpayer
from prosperr.years import current_year

from .base import OLD, ORDINARY, PERSON, REGIME, RESIDENT, Fixed, Rule, in_this_year, interest

S = RULES["sources"]
PROFIT = 1000000
BOOKS = "The person keeps books. The question is only about the item described; the rest of the profit is correct."


def itr3(regime: str, **facts) -> dict:
    facts = {"regime_option": {"filed_on": Fixed("2026-07-01")}} | facts if regime == "old" and current_year() == "2025-26" else facts
    result = compute_itr3(Itr3Taxpayer(income_year=current_year(), **in_this_year(PERSON | facts)))
    if result["issues"]:
        raise ValueError("; ".join(result["issues"]))
    return result[f"{regime}_regime"]


def itr4(regime: str, **facts) -> dict:
    result = compute_itr4(Itr4Taxpayer(income_year=current_year(), **in_this_year(PERSON | facts)))
    if result["issues"]:
        raise ValueError("; ".join(result["issues"]))
    return result[f"{regime}_regime"]


def shop(profit: int = PROFIT, **facts) -> dict:
    return dict(name="a", kind="business", turnover=5000000, net_profit=profit) | facts


def _added(regime: str = "new", **facts) -> int:
    """How much the item adds to the profit in the books."""
    return itr3(regime, businesses=[shop(**facts)])["business"]["businesses"][0]["profit"] - PROFIT


def _presumed(section, **facts) -> int:
    r = compute_itr4(Itr4Taxpayer(income_year=current_year(), **in_this_year(PERSON), presumptive=facts))
    return -1 if any("limit" in x for x in r["issues"]) else r["new_regime"]["business"][f"income_{section}"]


def _shop_presumed(turnover, through_bank, in_cash):
    return _presumed("44AD", businesses=[dict(name="a", turnover=turnover, received_through_bank=through_bank, received_in_cash=in_cash)])


def _doctor_presumed(receipts, in_cash):
    return _presumed("44ADA", professions=[dict(name="a", receipts=receipts, received_in_cash=in_cash)])


def _lorry(gross_weight_kg, months):
    return _presumed("44AE", goods_carriages=[dict(registration="a", gross_weight_kg=gross_weight_kg, months_owned=months)])


def _partners_pay(book_profit, pay):
    lorry = dict(registration="a", gross_weight_kg=13000, months_owned=1, declared_profit=book_profit)
    r = itr4("old", status="firm", presumptive=dict(goods_carriages=[lorry], partners_pay=dict(pay_of_working_partners=pay)))
    return book_profit - r["business"]["income_44AE"]


def _firm_tax(total_income):
    return round10(itr4("old", status="firm", presumptive=dict(businesses=[dict(name="a", turnover=20000000, received_through_bank=20000000, received_in_cash=0, declared_profit=total_income)]))["net_tax"])


def _non_resident(kind, receipts):
    return itr3("new", residence="non_resident", non_resident_businesses=[dict(kind=kind, receipts=receipts)])["total_income"]


def _depreciation(regime, rate_percent, opening_value, cost_of_new, put_to_use_on, sale_money):
    block = dict(kind="plant", rate_percent=rate_percent, opening_value=opening_value,
                 bought=[dict(cost=cost_of_new, put_to_use_on=put_to_use_on)] if cost_of_new else [], sold=[dict(amount=sale_money)] if sale_money else [])
    return itr3(regime, businesses=[shop(asset_blocks=[block])])["business"]["businesses"][0]["depreciation"]


def _more_depreciation(regime, cost, put_to_use_on):
    block = dict(kind="plant", rate_percent=15, bought=[dict(cost=cost, put_to_use_on=put_to_use_on, new_plant_of_manufacturer=True)])
    return itr3(regime, businesses=[shop(asset_blocks=[block])])["business"]["businesses"][0]["depreciation"]


DUES = dict(gst="tax_or_duty", employer_fund_contribution="employer_fund_contribution", bonus="bonus", bank_interest="loan_interest", leave_pay="leave_pay")


def _dues(kind, amount, paid_on):
    return _added(unpaid_dues=[dict(kind=DUES[kind], amount=amount, paid_on=paid_on)]) == 0


def _supplier(last_day_for_payment, paid_on):
    if paid_on and paid_on <= in_this_year(Fixed("2026-03-31")):
        return True  # paid within the year: nothing is left to enter
    return _added(unpaid_dues=[dict(kind="micro_or_small_supplier", amount=1000, paid_on=paid_on, supplier_time_limit=last_day_for_payment)]) == 0


def _staff_share(due_under_fund_law, credited_on):
    return _added(employees_fund_shares=[dict(amount=1000, due_on=due_under_fund_law, credited_on=credited_on)]) == 0


def _no_tds(payee, amount):
    return _added(not_allowed={"tds_not_paid_residents" if payee == "resident" else "tds_not_paid_non_residents": amount})


def _exempt_costs(direct_expenses, average_investment, expenses_claimed):
    return _added(not_allowed=dict(to_exempt_income=dict(direct_expenses=direct_expenses, average_investment=average_investment, expenses_claimed=expenses_claimed)))


def _stock_property(price, stamp_value):
    return price + _added(added_income=dict(property_sold=[dict(price=price, stamp_value=stamp_value)]))


def _spread(kind, spent, project_cost, year_number):
    kind = "preliminary" if kind == "before_starting" else "voluntary_retirement"
    return -_added(also_allowed=dict(spread=[dict(kind=kind, spent=spent, project_cost=project_cost, year_number=year_number)]))


def _crop(crop, profit):
    return itr3("new", businesses=[shop(profit, crop=crop)])["business"]["businesses"][0]["profit"]


def _head_office(adjusted_income, expenses):
    r = itr3("new", residence="non_resident", businesses=[shop(adjusted_income - expenses, head_office_expenses=expenses)])
    return adjusted_income - r["total_income"]


def _audit(kind, turnover, cash_over_5_percent):
    facts = dict(kind=kind, turnover=turnover, net_profit=turnover * 6 // 10, cash_over_5_percent=cash_over_5_percent, named_profession=kind == "profession")
    return bool(itr3("new", businesses=[shop() | facts])["audit_needed"])


def _due(who):
    firm = dict(name="f", pay=600000)
    facts = {
        "small_shop": dict(businesses=[shop()]), "audited_shop": dict(businesses=[shop(20000000, turnover=100000001)]),
        "partner_of_audited_firm": dict(firms=[firm | {"firm_is_audited": True}]), "partner_of_unaudited_firm": dict(firms=[firm | {"firm_is_audited": False}]),
        "shop_with_report_on_dealings_abroad": dict(businesses=[shop()], audit=dict(transfer_pricing_report=True)),
        "salary_only_with_old_business_loss": dict(salaries=[dict(gross_salary=900000)], losses_brought_forward=[dict(assessment_year="2023-24", return_filed_on_time=True, business=1000)]),
    }[who]
    return itr3("new", **facts)["due_date"]


def _option(chosen_in_earlier_year, given_up, this_year):
    given_up_now = given_up == "this_year"
    late = this_year == "chosen_late"
    if current_year() == "2025-26":
        option = {"filed_on": Fixed("2026-09-05") if late else Fixed("2026-08-01")} if this_year != "nothing" else {}
        filed = Fixed("2026-09-10") if late or this_year == "nothing" else Fixed("2026-08-20")
    else:
        option, filed = {}, Fixed("2026-08-20") if this_year == "chosen_in_time" else Fixed("2026-09-10")
    if chosen_in_earlier_year:
        option |= {"old_regime_chosen_earlier": True, "withdrawn_earlier": given_up == "earlier_year"} | ({"withdrawn_on": Fixed("2026-07-20")} if given_up_now else {})
    result = compute_itr3(Itr3Taxpayer(income_year=current_year(), **in_this_year(PERSON | dict(businesses=[shop()], regime_option=option, filing_date=filed))))
    return result["old_regime"]["usable"]


LOSS, INCOME = 100000, 1000000


def _losses(loss_from, income_from):
    businesses, facts = [], {}
    if loss_from == "depreciation":
        businesses.append(shop(0, asset_blocks=[dict(kind="plant", rate_percent=40, opening_value=250000)]))
    else:
        businesses.append(shop(-LOSS, kind={"business": "business", "intraday_shares": "speculation", "hospital": "specified"}[loss_from]))
    kinds = {"other_business": "business", "intraday_shares": "speculation", "hospital": "specified"}
    if income_from in kinds:
        businesses.append(shop(INCOME, kind=kinds[income_from]))
    elif income_from == "salary":
        facts["salaries"] = [dict(gross_salary=INCOME)]
    elif income_from == "interest":
        facts |= interest(INCOME)
    elif income_from == "rent":
        facts["house_properties"] = [dict(kind="let_out", annual_rent=INCOME)]
    else:
        facts["sales"] = [dict(kind="other_asset", bought_on=Fixed("2025-05-01"), sold_on=Fixed("2025-08-01"), sale_price=INCOME, cost=0)]
    r = itr3("old", businesses=businesses, **facts)
    left = sum(r["losses_carried_forward"].get(k, 0) for k in ("business", "speculation", "specified", "depreciation"))
    return left == 0


def _old_losses(loss_from, assessment_year, that_return_on_time, loss, income_from, income):
    kinds = {"other_business": "business", "intraday_shares": "speculation"}
    facts = dict(businesses=[shop(income, kind=kinds[income_from])]) if income_from in kinds else dict(salaries=[dict(gross_salary=income)]) if income_from == "salary" else interest(income)
    if loss_from == "depreciation":
        facts["depreciation_brought_forward"] = [dict(assessment_year=assessment_year, amount=loss)]
    else:
        facts["losses_brought_forward"] = [{"assessment_year": assessment_year, "return_filed_on_time": that_return_on_time, "business" if loss_from == "business" else "speculation": loss}]
    return sum(itr3("old", **facts)["losses_set_off"].values())


AUDITED = dict(businesses=[shop(20000000, turnover=100000001)])


def _units(kind, began_on, claim_number):
    r = itr3("old", **AUDITED, unit_profits=[dict(kind=kind, profit=1000000, began_on=began_on, claim_number=claim_number, audit_report_filed=True)])
    return sum(v for k, v in r["deductions_chapter_via"].items() if k != "total_allowed")


def _export_unit(began_on, put_into_reserve):
    r = itr3("old", **AUDITED, sez_units=[dict(began_on=began_on, profit=1000000, export_turnover=8000000, total_turnover=10000000, put_into_reserve=put_into_reserve)])
    return r["deductions_chapter_via"].get("10AA", 0)


def _new_staff(regime, pay, year_number, accounts_audited):
    business = AUDITED if accounts_audited else dict(businesses=[shop()])
    r = itr3(regime, **business, new_employees=[dict(year_number=year_number, pay=pay)], new_employees_report_filed=True)
    return r["deductions_chapter_via"].get("80JJAA", 0)


def _one_instalment(section, paid_on, paid):
    facts = dict(professions=[dict(name="a", receipts=2600000, received_in_cash=0)]) if section == "profession" else dict(
        goods_carriages=[dict(registration="a", gross_weight_kg=16000, months_owned=12, declared_profit=1300000)])
    return itr4("new", presumptive=facts, advance_tax=[dict(paid_on=paid_on, amount=paid)] if paid else [])["interest_234C"]


def _must_file(kind, receipts):
    return must_file_for_receipts(*(receipts, 0) if kind == "business" else (0, receipts))


BUSINESS = [
    Rule("presumptive_shop", "ITR-4", "Least profit of a small business", f"{ORDINARY} The person runs a shop, is eligible in every other way and uses section 44AD. What is the least profit the section presumes?",
         {"turnover": "turnover of the year", "through_bank": "part of it received by bank transfer, card or account payee cheque in time", "in_cash": "part of it received in cash; not more than turnover less through_bank"},
         "the profit in rupees, or -1 if the turnover is too high for the section", _shop_presumed, S["presumptive"]),
    Rule("presumptive_doctor", "ITR-4", "Least profit of a professional", f"{ORDINARY} The person is a doctor with an own practice and uses section 44ADA. What is the least profit the section presumes?",
         {"receipts": "gross receipts of the year, an even number", "in_cash": "part of them received in cash"}, "the profit in rupees, or -1 if the receipts are too high for the section", _doctor_presumed, S["presumptive"]),
    Rule("presumptive_lorry", "ITR-4", "Least profit from a goods carriage", f"{ORDINARY} The person owns one goods carriage and uses section 44AE. What is the least profit the section presumes from it?",
         {"gross_weight_kg": "gross vehicle weight in kilograms, a multiple of 1,000 or 500, up to 50,000", "months": "months or parts of a month it was owned in the year, 1 to 12"}, "the profit in rupees", _lorry, S["presumptive"]),
    Rule("partners_pay", "ITR-4", "Pay of partners allowed to a firm", "A partnership firm pays its working partners a salary that the deed authorises and provides for. How much of it is allowed as a deduction under section 40(b)? There is no interest to partners.",
         {"book_profit": "book profit as section 40(b) defines it, 13,000 or more and up to Rs 40,00,000", "pay": "salary to all the working partners together"}, "the deduction in rupees", _partners_pay, S["partners_pay"]),
    Rule("firm_tax", "ITR-4", "Tax of a partnership firm", "A partnership firm resident in India, not a limited liability partnership, has only business income at ordinary rates. All tax is paid in time. What is its total tax with cess, rounded as the Act says?",
         {"total_income": "total income, a multiple of 10, from Rs 12,00,000 to Rs 50,00,000"}, "tax in rupees", _firm_tax, S["firm"]),
    Rule("non_resident_receipts", "ITR-3", "Non-residents taxed on a share of receipts", "A non-resident individual has receipts of the kind named, all of them of the kind the special section taxes. What income does the section presume?",
         {"kind": "ships (section 44B), cruise_ships (section 44BBC), aircraft (section 44BBA), mineral_oil (services for it, section 44BB) or electronics (services for a factory of a resident company, section 44BBD)", "receipts": "receipts in rupees, a multiple of 1,00,000"},
         "income in rupees", _non_resident, S["presumptive"]),
    Rule("depreciation", "ITR-3", "Depreciation on a block of machinery", f"{RESIDENT} A trader (no additional depreciation) has one block of machinery. One asset may have been bought and one of the older ones sold in the year. How much depreciation is allowed on the block?",
         REGIME | {"rate_percent": "15, 30, 40 or 45: the rate of the block in Appendix I. In the new regime use the rate it may be claimed at", "opening_value": "written down value at the start of the year", "cost_of_new": "cost of the asset bought, 0 if none",
                   "put_to_use_on": "date the bought asset was put to use, which is also the date it was bought, YYYY-MM-DD, within the year", "sale_money": "money received for the asset sold, 0 if none, less than opening_value plus cost_of_new"},
         "depreciation in rupees", _depreciation, S["depreciation"]),
    Rule("more_depreciation", "ITR-3", "Depreciation on a manufacturer's new machine", f"{RESIDENT} A manufacturer of articles buys one new machine that qualifies for every depreciation there is and belongs to the 15% block, which is otherwise empty. How much depreciation is allowed for this year in all?",
         REGIME | {"cost": "cost of the machine", "put_to_use_on": "date it was bought and put to use, YYYY-MM-DD, within the year"}, "all depreciation of this year in rupees", _more_depreciation, S["depreciation"]),
    Rule("paid_later", "ITR-3", "Expenses allowed only when paid", f"{ORDINARY} {BOOKS} The business is not audited and the return is filed by its due date. An expense of this year was unpaid on the last day of the year. Is it deductible for this year?",
         {"kind": "gst, employer_fund_contribution (the employer's own share of provident fund), bonus, bank_interest or leave_pay", "amount": "rupees", "paid_on": "day it was paid after the year, YYYY-MM-DD, or null if it is still unpaid"},
         "true or false", _dues, S["business"]),
    Rule("small_supplier", "ITR-3", "Late payment to a small supplier", f"{ORDINARY} {BOOKS} The business is not audited. Goods were bought from a micro enterprise in this year. Is the expense deductible for this year?",
         {"last_day_for_payment": "last day allowed for the payment by section 15 of the MSMED Act, 2006, YYYY-MM-DD", "paid_on": "day it was paid, YYYY-MM-DD, or null if still unpaid when the return is filed on its due date"}, "true or false", _supplier, S["business"]),
    Rule("staff_fund_share", "ITR-3", "Employees' share of provident fund", f"{ORDINARY} {BOOKS} The business is not audited and files its return on the due date. It cut the employees' own share of provident fund from their pay. Is the amount deductible for this year?",
         {"due_under_fund_law": "last day for the deposit under the fund's law, YYYY-MM-DD, within the year", "credited_on": "day it was credited to the employees' accounts, YYYY-MM-DD, or null if not by the day of the return"}, "true or false", _staff_share, S["business"]),
    Rule("no_tax_deducted", "ITR-3", "Expenses without tax deducted at source", f"{ORDINARY} {BOOKS} Fees on which tax had to be deducted at source were paid without deducting any. The payee did not file a return and the tax was not paid later. How much of the fees is disallowed?",
         {"payee": "resident or non_resident", "amount": "fees in rupees"}, "amount disallowed in rupees", _no_tds, S["business"]),
    Rule("costs_of_exempt_income", "ITR-3", "Expenses related to exempt income", f"{ORDINARY} {BOOKS} The person also holds investments whose income is exempt, and had such income. The tax officer's method in the Rules is used. How much expense is disallowed under section 14A?",
         {"direct_expenses": "expenses directly for that income", "average_investment": "annual average of the monthly averages of the value of those investments", "expenses_claimed": "all expenses claimed in the profit and loss account, direct_expenses included"},
         "amount disallowed in rupees", _exempt_costs, S["business"]),
    Rule("property_as_stock", "ITR-3", "Flats sold by a builder", f"{ORDINARY} The person is a builder and sold a flat held as stock-in-trade. What is taken as its sale price for the profit?",
         {"price": "price received", "stamp_value": "value for stamp duty on the day of the agreement and of the sale"}, "rupees", _stock_property, S["business"]),
    Rule("spread_expenses", "ITR-3", "Expenses spread over years", f"{ORDINARY} {BOOKS} Expenses that qualify under the section are deducted in parts. How much is deductible in the year asked for? before_starting: section 35D, expenses before the business began. staff_leaving: section 35DDA, payments under a voluntary retirement scheme.",
         {"kind": "before_starting or staff_leaving", "spent": "amount spent in all", "project_cost": "cost of the project; 0 for staff_leaving", "year_number": "1 for the first year with a deduction, 2 for the next, and so on up to 11"},
         "deduction of that year in rupees", _spread, S["business"]),
    Rule("own_crop", "ITR-3", "Tea, coffee and rubber grown and processed by the person", f"{ORDINARY} The person grows the crop in India and processes it. How much of the profit is taxed as business income?",
         {"crop": "rubber (made into sheets or latex), coffee_cured (grown and cured), coffee_roasted (grown, cured, roasted and ground) or tea", "profit": "profit of growing and processing together, a multiple of 1,000"}, "business income in rupees", _crop, S["business"]),
    Rule("head_office", "ITR-3", "Head office expenses of a non-resident", "A non-resident individual has a business in India and executive and general expenses at the head office abroad that all relate to it. There is no other income and no deduction or loss. How much of the expenses is allowed under section 44C?",
         {"adjusted_income": "adjusted total income as section 44C defines it, a profit", "expenses": "head office expenses"}, "deduction in rupees", _head_office, S["business"]),
    Rule("audit_needed", "ITR-3", "When accounts must be audited", f"{ORDINARY} The person has one business (a shop) or one profession (a doctor's practice), a profit of 60% of the receipts, and never used presumptive taxation. No other law needs an audit. Must the accounts be audited under section 44AB?",
         {"kind": "business or profession", "turnover": "turnover or gross receipts", "cash_over_5_percent": "true if more than 5% of all receipts, or more than 5% of all payments, were in cash"}, "true or false", _audit, S["audit"]),
    Rule("business_due_dates", "ITR-3", "Due date of the return with a business", f"{ORDINARY} By when must the first return for this year be filed? Give one case for each. If `notifications/` holds an order that moved a date, use the later date. If the date falls on a Sunday, say so in `notes`, and give the next day.",
         {"who": "small_shop (no audit), audited_shop (audit under section 44AB), partner_of_audited_firm (gets pay from it), partner_of_unaudited_firm (gets pay from it), shop_with_report_on_dealings_abroad (a report under section 92E is needed) or salary_only_with_old_business_loss"},
         "date, YYYY-MM-DD", _due, S["due_date_audit"]),
    Rule("regime_with_business", "ITR-3", "Choosing the old regime with business income", "A resident individual aged 35 has business income in this year and in every earlier year, needs no audit, and wants the old regime (opting out of section 115BAC(1A)). Is the old regime open for this year?",
         {"chosen_in_earlier_year": "true if the person opted out in the proper way for an earlier year", "given_up": "never, earlier_year (the option was withdrawn for an earlier year) or this_year (it is withdrawn for this year). Only never if chosen_in_earlier_year is false",
          "this_year": "nothing (no option is exercised for this year), chosen_in_time or chosen_late (the option is exercised, before or after the last day for it)"}, "true or false", _option, "s.115BAC(6), Rule 21AGA"),
    Rule("business_losses", "ITR-3", "Which income a business loss can be set against", f"{OLD} The return is filed in time. The person has one loss of this year of Rs {LOSS:,} and one income of this year of Rs {INCOME:,}, and nothing else. Can the loss be set off against the income in this year? Give every loss with every income: 28 cases, or fewer if the pair is the same business.",
         {"loss_from": "business (an ordinary one, before depreciation), intraday_shares (shares bought and sold without delivery), hospital (a specified business of section 35AD) or depreciation (of an ordinary business without other profit or loss)",
          "income_from": "salary, interest, rent (house property), short_term_gold (short-term gain on gold), other_business (ordinary), intraday_shares or hospital"}, "true or false", _losses, S["losses"]),
    Rule("earlier_business_losses", "ITR-3", "Business losses of earlier years", f"{OLD} A loss or depreciation computed for one earlier year is still unused. This year there is only the income named. How much is set off this year?",
         {"loss_from": "business, intraday_shares (speculation) or depreciation (unabsorbed)", "assessment_year": "assessment year of the loss, such as 2019-20, up to 2025-26", "that_return_on_time": "true if the return of that year was filed by its due date",
          "loss": "unused amount in rupees", "income_from": "salary, interest, other_business (ordinary) or intraday_shares", "income": "the income before any set-off; gross salary for salary"}, "amount set off in rupees", _old_losses, S["losses"]),
    Rule("unit_profits", "ITR-3", "Deduction for the profit of certain units", f"{OLD} The accounts are audited, the report for the section is filed and the return is in time. One unit that meets every condition not mentioned here made a profit of Rs 10,00,000, and there is much other income. How much of the profit is deductible?",
         {"kind": "power (generation, section 80-IA), food_processing (handling of fruit and vegetables, section 80-IB(11A)), north_east (section 80-IE), biodegradable_waste (section 80JJA), sez_developer (section 80-IAB) or ifsc_unit (section 80LA(1A))",
          "began_on": "date the unit began to operate, or got its permission, YYYY-MM-DD, not before 2008", "claim_number": "this is the 1st, 2nd, 3rd ... year in which the deduction is claimed, without a gap. For kinds where the years run from the start, count from began_on"},
         "deduction in rupees", _units, S["units"]),
    Rule("export_unit", "ITR-3", "Unit in a special economic zone", f"{OLD} The return is in time and the report is filed. A unit in a special economic zone made a profit of Rs 10,00,000. Its export turnover, received in time, is Rs 80,00,000 of a total turnover of Rs 1,00,00,000. How much is deductible under section 10AA?",
         {"began_on": "date the unit began to provide services, YYYY-MM-DD, not before 2009", "put_into_reserve": "amount credited to the re-investment reserve in this year"}, "deduction in rupees", _export_unit, S["units"]),
    Rule("new_staff", "ITR-3", "Deduction for new employees", f"{RESIDENT} The person has a business that took on more staff. All conditions about the employees are met and the accountant's report is filed in time. How much is deductible under section 80JJAA for this year?",
         REGIME | {"pay": "additional employee cost of the year the staff joined", "year_number": "1 if they joined this year, 2 or 3 if one or two years earlier", "accounts_audited": "true if section 44AB applies to the person"}, "deduction in rupees", _new_staff, S["units"]),
    Rule("one_instalment", "ITR-4", "Interest for late advance tax with presumptive income", f"{ORDINARY} The only income is a profit of Rs 13,00,000 declared under the section named. No tax was deducted, and the tax for the year is Rs 78,000 with cess. How much interest is due under section 234C?",
         {"section": "profession (section 44ADA) or lorries (goods carriages, section 44AE)", "paid_on": "day the only advance tax was paid, YYYY-MM-DD, within the year", "paid": "amount paid, 0 if none"}, "interest in rupees", _one_instalment, S["advance_tax"]),
    Rule("must_file_receipts", "ITR-4", "Who must file because of receipts", f"{ORDINARY} The person has a shop taxed under section 44AD or a practice taxed under section 44ADA, and no other business. Leave out every rule that looks at the income or at anything but the receipts. Must a return be filed because of the receipts? The Income-tax Rules decide this.",
         {"kind": "business or profession", "receipts": "turnover or gross receipts of the year in rupees"}, "true or false", _must_file, S["must_file_receipts"]),
]
