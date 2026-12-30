"""The mistakes themselves, at least one for each rule. Two of them we really made earlier."""
from datetime import date
from fractions import Fraction
from unittest.mock import patch

from prosperr.common import RULES
from prosperr.itr2 import exemptions, heads, losses, sales
from prosperr.years import FIRST, current_year

from .mistakes import Mistake
from .rules.base import Fixed, in_this_year
from .rules.next_year import NOT_YET


def _rule(value, *path):
    """The rules file says `value` for a moment. It is looked up when used, as each year has its own file."""
    def change():
        *parents, last = path
        where = RULES
        for p in parents:
            where = where[p]
        return patch.dict(where, {last: in_this_year(value)})
    return change


def _cost_without_sale_price(s, price, long_term):
    return max(s.cost, s.fair_value_2018 or 0) if s.bought_on < date(2018, 2, 1) else s.cost


_add_months = exemptions.add_months
_no_relief = lambda: patch("prosperr.itr2.tax._at_floor", lambda floor, income, tax, *_: (tax, 0))  # noqa: E731

MISTAKES = [
    Mistake("rebate", "Limit of Rs 7 lakh, from the year before", _rule(700000, "new", "rebate_income_limit")),
    Mistake("rebate", "No relief just above the limit", _rule(False, "new", "rebate_marginal_relief")),
    Mistake("house_interest", "Repair loans get the full limit", _rule(200000, "house_property", "self_occupied_interest_cap_repairs_or_old_loan")),
    Mistake("house_interest", "Limit of Rs 1.5 lakh, from before 2014", _rule(150000, "house_property", "self_occupied_interest_cap")),
    Mistake("rent_without_hra", "Yearly limit, whatever the number of months", facts=lambda f: f | {"months": 12}, real=True),
    Mistake("rent_without_hra", "Limit of Rs 2,000 a month, from before 2016", _rule(2000, "deductions", "80gg_cap_per_month")),
    Mistake("itr1_income_limit", "Tax-free share gains left out of the limit", facts=lambda f: f | {"gain_112a": 0}, real=True),
    Mistake("late_fee", "The same fee for smaller incomes", _rule(5000, "late_fee", "up_to_limit")),
    Mistake("late_fee", "Due date a month late", _rule(Fixed("2026-08-31"), "due_date")),
    Mistake("share_gains", "Tax-free part of Rs 1 lakh, from before July 2024", _rule(100000, "special_rates", "long_term_112A", "free")),
    Mistake("share_gains", "Rate of 10%, from before July 2024", _rule(10, "special_rates", "long_term_112A", "percent")),
    Mistake("old_shares", "Value of 2018 not limited to the sale price", lambda: patch.object(sales, "_cost", _cost_without_sale_price)),
    Mistake("old_shares", "Used for shares bought after January 2018 too", _rule("2024-01-01", "capital_gains", "fair_value_2018_if_acquired_before")),
    Mistake("bonds", "No limit on the bonds", _rule(10**9, "capital_gains", "bonds_54ec_cap")),
    Mistake("bonds", "A year to buy the bonds", lambda: patch.object(exemptions, "add_months", lambda d, m: _add_months(d, 12 if m == 6 else m))),
    Mistake("surcharge", "37% above Rs 5 crore, as in the old regime", _rule([[5000000, 10], [10000000, 15], [20000000, 25], [50000000, 37]], "new", "surcharge")),
    Mistake("surcharge", "No marginal relief", _no_relief),
    Mistake("residence", "120 days for visitors never applied", _rule(182, "residence", "days_for_visitor_with_high_income")),
    Mistake("residence", "Ten non-resident years needed instead of nine", _rule(10, "residence", "non_resident_years")),

    # Salary, houses and other sources
    Mistake("salary", "New standard deduction in the old regime", _rule(75000, "old", "standard_deduction")),
    Mistake("salary", "Entertainment allowance for everyone", facts=lambda f: f | {"employer": "central_government"}),
    Mistake("hra", "50% of pay in every city", facts=lambda f: f | {"city": "Mumbai"}),
    Mistake("hra", "Exempt in the new regime too", facts=lambda f: f | {"regime": "old"}),
    Mistake("retirement_limits", "Leave encashment limit of Rs 3 lakh, from before 2023", _rule(300000, "retirement_exempt_limits", "leave_encashment")),
    Mistake("retirement_limits", "Earlier exemptions forgotten", facts=lambda f: f | {"exempt_in_earlier_years": 0}),
    Mistake("house_income", "No 30% deduction", _rule(0, "house_property", "standard_deduction_percent")),
    Mistake("house_income", "Interest on an own home in the new regime", facts=lambda f: f | {"regime": "old"}),
    Mistake("own_use_houses", "Only one house, from before 2019", _rule(1, "max_self_occupied_houses")),
    Mistake("family_pension", "Rs 25,000 in the new regime, as on the portal", _rule(25000, "new", "family_pension_cap")),
    Mistake("dividend_costs", "All the interest deducted", _rule(100, "dividend_interest_percent")),
    Mistake("gifts", "Only the part above the limit", facts=lambda f: f | {"money": max(0, f["money"] - 50000)}),
    Mistake("gifts", "No margin for land", _rule(0, "gifts", "land_tolerance_percent")),
    Mistake("compensation_interest", "Taxed in full", facts=lambda f: f | {"interest_on_compensation": 2 * f["interest_on_compensation"]}),
    Mistake("life_insurance", "Premiums not deducted", facts=lambda f: f | {"premiums_paid": 0}),
    Mistake("trust_repayments", "Taxed from the first rupee", facts=lambda f: f | {"issue_price": 0}),
    Mistake("trust_repayments", "Taxed again each year", facts=lambda f: f | {"taxed_earlier": 0}),
    Mistake("buyback", "Only the profit taxed as dividend", facts=lambda f: f | {"received": max(0, f["received"] - f["cost"])}),
    # Deductions
    Mistake("savings", "Rs 1 lakh for savings, from before 2014", _rule(100000, "deductions", "80c_group_cap")),
    Mistake("savings", "No limit on the extra contribution", _rule(10**9, "deductions", "80ccd1b_cap")),
    Mistake("nps_no_job", "10% as for employees", _rule(10, "deductions", "80ccd1_percent_of_gti_non_employee")),
    Mistake("employer_nps", "10% in the new regime, from before 2024", _rule(10, "new", "employer_nps_percent")),
    Mistake("employer_nps", "14% for everyone", _rule(14, "old", "employer_nps_percent")),
    Mistake("health", "The lower limit for older parents", _rule(25000, "deductions", "80d_cap_senior")),
    Mistake("health", "No limit on check-ups", _rule(10**6, "deductions", "80d_preventive_cap")),
    Mistake("disability", "Severe disability from 90%", facts=lambda f: f | {k: 79 if 80 <= f[k] < 90 else f[k] for k in ("own_disability", "dependant_disability")}),
    Mistake("disability", "The higher limit for every patient", _rule(100000, "deductions", "80ddb_cap")),
    Mistake("home_loan", "Value of the house not looked at", facts=lambda f: f | {"house_value": 0}),
    Mistake("home_loan", "Another house not looked at", facts=lambda f: f | {"owned_another_house": False}),
    Mistake("vehicle_loan", "Loans of any year", facts=lambda f: f | {"sanctioned_on": "2020-01-01"}),
    Mistake("interest_received", "Rs 10,000 for older people too", _rule(10000, "deductions", "80ttb_cap")),
    Mistake("donations", "No limit from sub-section (4)", _rule(100, "deductions", "80g_qualifying_percent")),
    Mistake("agniveer", "Own contribution in the new regime too", facts=lambda f: f | {"regime": "old"}),
    Mistake("regime_deductions", "Everything allowed in the new regime", facts=lambda f: f | {"regime": "old"}),
    Mistake("royalties", "No limit", _rule(10**9, "deductions", "royalty_cap")),
    Mistake("royalties", "Late returns allowed", facts=lambda f: f | {"filed_on": Fixed("2026-07-01")}),
    # Tax
    Mistake("slabs", "New slabs of the year before", _rule([[300000, 0], [700000, 5], [1000000, 10], [1200000, 15], [1500000, 20], [None, 30]], "new", "slabs")),
    Mistake("slabs", "No higher exemption from 60", facts=lambda f: f | {"age": 35} if f["age"] < 80 else f),
    Mistake("final_amount", "Cess of 3%, from before 2018", _rule(3, "cess_percent")),
    Mistake("rebate_with_gains", "Rs 7 lakh, from the year before", _rule(700000, "new", "rebate_income_limit")),
    Mistake("rebate_with_gains", "Gains left out of the old regime's limit", _rule(10**9, "old", "rebate_income_limit")),
    Mistake("unused_exemption", "Allowed to non-residents too", facts=lambda f: f | {"resident": True}),
    Mistake("farm_income", "Farm income ignored", _rule(10**12, "agricultural_income_limit")),
    Mistake("old_surcharge", "25% at most, as in the new regime", _rule([[5000000, 10], [10000000, 15], [20000000, 25]], "old", "surcharge")),
    Mistake("surcharge_on_gains", "No 15% limit for gains", _rule([], "special_rates", "long_term_112", "capped")),
    Mistake("winnings", "Loss of tickets deducted", facts=lambda f: f | {"winnings": f["winnings"] - f["cost_of_playing"]}),
    Mistake("winnings", "Taxed at 20%", _rule(20, "special_rates", "lottery", "percent")),
    Mistake("unexplained_money", "No surcharge below Rs 50 lakh", _rule(0, "special_rates", "unexplained", "fixed_surcharge")),
    Mistake("flat_rates", "Dividend of a non-resident at 10%", _rule(10, "special_rates", "dividend_115A", "percent")),
    Mistake("minimum_tax", "Applies below Rs 20 lakh too", _rule(0, "minimum_tax", "income_limit")),
    Mistake("minimum_tax_credit", "Used in the new regime too", facts=lambda f: f | {"regime": "old"}),
    # Gains
    Mistake("holding_period", "Three years for everything but shares", lambda: patch.dict(RULES["capital_gains"]["months_for_long_term"], {"land_or_building": 36, "unlisted_shares": 36, "other_asset": 36})),
    Mistake("holding_period", "The giver's time not counted", facts=lambda f: f | {"donor_bought_on": None}),
    Mistake("old_land", "No choice of 20% with indexation", _rule("1990-01-01", "capital_gains", "old_land_acquired_before")),
    Mistake("old_land", "Value of 2001 not used", facts=lambda f: f | {"value_on_1_april_2001": 0}),
    Mistake("sale_value", "Margin of 5%, from before 2020", _rule(105, "capital_gains", "stamp_value_tolerance_percent")),
    Mistake("new_house", "No limit of Rs 10 crore", _rule(10**12, "capital_gains", "new_house_cost_cap")),
    Mistake("new_house", "Two houses for any gain", _rule(10**12, "capital_gains", "two_houses_gain_limit")),
    Mistake("house_from_other_asset", "Other houses not looked at", facts=lambda f: f | {"other_houses_owned": 0}),
    Mistake("house_from_other_asset", "All that was spent, not the share of it", facts=lambda f: f | {"spent": max(f["spent"], f["sale_price"])}),
    Mistake("farm_land", "Use of the land not looked at", facts=lambda f: f | {"used_for_farming_two_years": True}),
    Mistake("crypto", "A loss set against the other gain", facts=lambda f: f | {"price_1": f["price_1"] + f["price_2"], "cost_1": f["cost_1"] + f["cost_2"], "price_2": 0, "cost_2": 0}),
    # Losses
    Mistake("house_loss", "No limit of Rs 2 lakh", _rule(10**9, "house_property", "loss_setoff_cap")),
    Mistake("house_loss", "The same in the new regime", facts=lambda f: f | {"regime": "old"}),
    Mistake("share_losses", "Kept in a late return too", facts=lambda f: f | {"filed_on": Fixed("2026-07-01")}),
    Mistake("losses_across", "Long-term losses against any gain", lambda: patch.object(losses, "_is_gain", lambda pool, kind: pool.startswith(("long_term", "short_term")))),
    Mistake("earlier_losses", "Never too old", lambda: patch.object(losses, "in_time", lambda *_: True)),
    Mistake("earlier_losses", "Late returns of that year accepted", facts=lambda f: f | {"that_return_on_time": True}),
    # Non-residents, families, shared and foreign income
    Mistake("who_can_claim", "Families treated as individuals", facts=lambda f: f | {"who": "resident"} if f["who"] == "family" else f),
    Mistake("who_can_claim", "Non-residents treated as residents", facts=lambda f: f | {"who": "resident"} if f["who"] == "non_resident" else f),
    Mistake("minor_children", "Exempt in the new regime too", facts=lambda f: f | {"regime": "old"}),
    Mistake("minor_children", "No exemption", lambda: patch.object(heads, "_less_minor_exemption", lambda x: (x, 0))),
    Mistake("goa_couple", "Nothing shared", facts=lambda f: f | {"own_interest": 2 * f["own_interest"], "own_rent": 2 * f["own_rent"], "spouse_interest": 0, "spouse_rent": 0}),
    Mistake("treaty_rate", "Certificate not needed", facts=lambda f: f | {"certificate": True}),
    Mistake("foreign_tax_credit", "All the foreign tax", facts=lambda f: f | {"foreign_income": f["foreign_income"] * 10}),
    Mistake("non_resident_dividend", "Taxed at 10%", _rule(10, "special_rates", "dividend_115A", "percent")),
    Mistake("assets_schedule", "Rs 50 lakh, from the year before last", _rule(5000000, "assets_disclosed_above")),
    # Returns, interest and fees
    Mistake("late_interest", "Due date a month late", _rule(Fixed("2026-08-31"), "due_date")),
    Mistake("advance_tax_interest", "Charged to older people too", facts=lambda f: f | {"age": 35}),
    Mistake("advance_tax_interest", "Charged below Rs 10,000 too", _rule(0, "advance_tax", "threshold")),
    Mistake("interest_after_payment", "Payment ignored", facts=lambda f: f | {"paid_before_filing": 0}),
    Mistake("instalments", "Threshold ignored", _rule(0, "advance_tax", "threshold")),
    Mistake("instalments_with_gain", "Gain counted from the start of the year", facts=lambda f: f | {"gain_on": Fixed("2025-04-10")}),
    Mistake("who_must_file", "Tax deducted not looked at", facts=lambda f: f | {"tax_deducted": 0}),
    Mistake("who_must_file", "The same limit for older people", _rule({"others": 25000, "senior": 25000}, "must_file_tds_tcs")),
    Mistake("itr1_facts", "Small share gains refused, as before", facts=lambda f: f | {"fact": "short_term_shares"} if f["fact"] == "long_term_shares_125000" else f),
    Mistake("old_regime_date", "Any time before the year ends", _rule(Fixed("2026-12-31"), "due_date")),
    Mistake("revised_fee", "The same fee for smaller incomes", _rule({"income_limit": 0, "up_to_limit": 1000, "above_limit": 5000}, "revised_return", "fee")),
    Mistake("additional_tax", "Notice makes no difference", facts=lambda f: f | {"in_reply_to_section_148_notice": False}),
    Mistake("updated_allowed", "Bars not looked at", facts=lambda f: f | {"fact": "none"}),

    # Business
    Mistake("presumptive_shop", "8% on money through the bank too", _rule(8, "presumptive", "business", "percent_through_bank")),
    Mistake("presumptive_shop", "Limit of Rs 2 crore whatever the cash", _rule(20000000, "presumptive", "business", "turnover_limit_little_cash")),
    Mistake("presumptive_doctor", "Limit of Rs 50 lakh whatever the cash", _rule(5000000, "presumptive", "profession", "receipts_limit_little_cash")),
    Mistake("presumptive_lorry", "Rs 7,500 a month for every weight", _rule(100000, "presumptive", "goods_carriages", "heavy_above_kg")),
    Mistake("partners_pay", "Limits from before April 2024", _rule(300000, "partners_pay", "first_slab")),
    Mistake("firm_tax", "Rate of 25%, as for companies", _rule(25, "firm", "percent")),
    Mistake("non_resident_receipts", "Cruise ships like other ships", facts=lambda f: f | {"kind": "ships"} if f["kind"] == "cruise_ships" else f),
    Mistake("depreciation", "Days of use not looked at", _rule(0, "depreciation", "days_for_full_rate")),
    Mistake("more_depreciation", "Additional depreciation in the new regime too", facts=lambda f: f | {"regime": "old"}),
    Mistake("paid_later", "Never allowed when paid after the year", facts=lambda f: f | {"paid_on": None}),
    Mistake("small_supplier", "Allowed if paid by the date of the return, as for other dues", facts=lambda f: f | {"last_day_for_payment": Fixed("2027-03-31")}),
    Mistake("staff_fund_share", "Always allowed", facts=lambda f: f | {"credited_on": f["due_under_fund_law"]}),
    Mistake("no_tax_deducted", "Disallowed in full for residents", _rule(100, "business", "tds_resident_percent")),
    Mistake("costs_of_exempt_income", "Half a percent of the investments, as before 2016", _rule(Fraction(1, 2), "business", "exempt_income_expense_percent")),
    Mistake("property_as_stock", "No tolerance", _rule(100, "business", "stamp_value_tolerance_percent")),
    Mistake("spread_expenses", "Ten years, as before 1998", _rule({"years": 10, "project_cost_percent": 5}, "business", "preliminary_expenses")),
    Mistake("own_crop", "40% for every crop", facts=lambda f: f | {"crop": "tea"}),
    Mistake("head_office", "Allowed in full", _rule(100, "business", "head_office_percent")),
    Mistake("audit_needed", "Rs 1 crore whatever the cash", facts=lambda f: f | {"cash_over_5_percent": True}),
    Mistake("business_due_dates", "31 July for everyone", _rule(Fixed("2026-07-31"), "due_date_profession")),
    Mistake("regime_with_business", "Choice made afresh each year", facts=lambda f: f | {"chosen_in_earlier_year": False, "given_up": "never"}),
    Mistake("business_losses", "Business loss against salary", facts=lambda f: f | {"income_from": "interest"} if f["income_from"] == "salary" else f),
    Mistake("earlier_business_losses", "A late return makes no difference", facts=lambda f: f | {"that_return_on_time": True}),
    Mistake("earlier_business_losses", "Eight years for speculation too", _rule(8, "losses", "years_forward", "speculation")),
    Mistake("unit_profits", "Food processing in full for ten years", _rule([[10, 100]], "units", "years", "food_processing")),
    Mistake("export_unit", "In full for ten years", _rule([[10, 100], [15, 50]], "units", "sez_years")),
    Mistake("new_staff", "Audit not looked at", facts=lambda f: f | {"accounts_audited": True}),
    Mistake("one_instalment", "Four instalments for professionals too", facts=lambda f: f | {"section": "lorries"}),
    Mistake("must_file_receipts", "Limits of the audit", _rule({"business": 10000000, "profession": 5000000}, "must_file_receipts")),
]

# Mistakes that would only be right for 2025-26, and what the new Act changed: each would be last year's rule.
CHANGED = {"Rs 25,000 in the new regime, as on the portal", "Only the profit taxed as dividend", "Entertainment allowance for everyone",
           "Used in the new regime too"}
LAST_YEAR = [
    Mistake("salary", "Entertainment allowance deducted", _rule(5000, "deductions", "entertainment_cap")),
    Mistake("hra", "50% of pay in four cities only", _rule(["Mumbai", "Delhi", "Kolkata", "Chennai"], "hra_50_percent_cities")),
    Mistake("family_pension", "Rs 15,000 in the new regime", _rule(15000, "new", "family_pension_cap")),
    Mistake("dividend_costs", "Interest deducted up to 20%", _rule(20, "dividend_interest_percent")),
    Mistake("buyback", "Taxed as a dividend", _rule("dividend", "buyback")),
    Mistake("unexplained_money", "Rate of 60%", _rule(60, "special_rates", "unexplained", "percent")),
    Mistake("disability", "A flat sum for a dependant", _rule(True, "deductions", "80dd_is_flat")),
    Mistake("minimum_tax_credit", "Not used in the new regime", _rule(False, "minimum_tax", "credit_in_new_regime")),
    Mistake("losses_across", "Losses set against lottery winnings", _rule(True, "losses", "against_winnings")),
    Mistake("old_land", "Index of the year before", lambda: patch.dict(RULES["capital_gains"]["cost_inflation_index"], {"2026": 376})),
]


def mistakes_of_the_year() -> list[Mistake]:
    if current_year() == FIRST:
        return MISTAKES
    return [m for m in MISTAKES if m.name not in CHANGED and m.rule not in NOT_YET] + LAST_YEAR
