"""Input for what the Income-tax Act adds to or takes off the profit in the books. Every amount is one that is IN the profit and loss account
unless the field says otherwise."""
from datetime import date
from typing import Literal

from pydantic import Field, model_validator

from ..models import Base, Rupees


class UnpaidDue(Base):
    """An expense of the year that the law allows only when it is paid (s.43B), and that was unpaid on the last day of the year. For a micro or small
    supplier, also one paid late within the year is allowed, so leave it out."""
    kind: Literal["tax_or_duty", "employer_fund_contribution", "bonus", "loan_interest", "leave_pay", "railways", "micro_or_small_supplier"] = Field(description="tax_or_duty: GST, customs, professional tax. loan_interest: to a bank, a notified finance company or a public financial institution; interest turned into a new loan is not paid. micro_or_small_supplier: registered manufacturers and service providers, not traders.")
    amount: Rupees
    paid_on: date | None = Field(description="null if still unpaid when the return is filed.")
    supplier_time_limit: date | None = Field(None, description="Only for micro_or_small_supplier: last day allowed for payment, 15 days after acceptance of the goods or up to 45 days if agreed in writing.")

    @model_validator(mode="after")
    def _check(self):
        if (self.kind == "micro_or_small_supplier") != (self.supplier_time_limit is not None):
            raise ValueError("supplier_time_limit is needed for a micro_or_small_supplier, and only for one")
        return self


class EmployeesFundShare(Base):
    """Employees' own share of provident fund, ESI and the like, taken from their pay. It is income unless it reached the fund in time."""
    amount: Rupees
    due_on: date = Field(description="Last day under the fund's own law, usually the 15th of the next month.")
    credited_on: date | None = Field(description="Day it reached the fund. null if not yet.")


class ExemptIncomeExpense(Base):
    """Expenses related to investments whose income is exempt, such as a partner's share of profit (s.14A, Rule 8D). It applies even in a year without such income."""
    direct_expenses: Rupees = Field(0, description="Expenses only for that income.")
    average_investment: Rupees = Field(0, description="Average over the year of the monthly average value of those investments.")
    expenses_claimed: Rupees = Field(description="All expenses in the profit and loss account: the amount added back cannot be more.")


class NotAllowed(Base):
    """Expenses in the profit and loss account that are not allowed. Give the whole expense: the engine takes the part the law disallows."""
    personal: Rupees = Field(0, description="Personal expenses, including the private part of a car, phone or home (s.37, 38).")
    capital: Rupees = Field(0, description="Capital expenses. Enter an asset in asset_blocks as well.")
    not_for_business: Rupees = Field(0, description="Not wholly for the business: donations, corporate social responsibility, advertisements in a party's souvenir.")
    penalties_and_offences: Rupees = Field(0, description="Fines, bribes, gifts to doctors against their code, and settling proceedings under the notified laws (s.37(1) Explanations).")
    income_tax: Rupees = Field(0, description="Income tax, with its interest, and tax paid abroad (s.40(a)(ii)). Leave out if net_profit is before tax.")
    tds_not_paid_residents: Rupees = Field(0, description="Payments to residents on which TDS was due but not deducted, or not deposited by the due date of the return. 30% is disallowed. Leave out payees who showed the income and paid the tax with Form 26A.")
    tds_not_paid_non_residents: Rupees = Field(0, description="The same for interest, royalty, fees and other taxable sums to non-residents. Disallowed in full.")
    salary_abroad_without_tds: Rupees = Field(0, description="Salary payable outside India or to a non-resident without TDS.")
    tax_on_employees_perquisites: Rupees = Field(0, description="Tax the employer paid on perquisites not paid in money (s.40(a)(v)).")
    too_much_to_relatives: Rupees = Field(0, description="Part of payments to relatives and related concerns above the market value (s.40A(2)).")
    cash_payments: Rupees = Field(0, description="Expenses paid to one person in one day in cash, or by a cheque that is not account payee, above Rs 10,000 (Rs 35,000 for hiring goods carriages). Add such payments made this year for expenses allowed in an earlier year (s.40A(3A)). Leave out what Rule 6DD excuses, such as payments to banks, the Government or farmers for their produce.")
    gratuity_provision: Rupees = Field(0, description="Provision for gratuity that has not become payable and was not put into an approved fund (s.40A(7)).")
    unapproved_funds: Rupees = Field(0, description="Employer's payments to funds or trusts for staff that no law requires (s.40A(9)).")
    expected_losses: Rupees = Field(0, description="Marked-to-market and other expected losses that the ICDS do not allow (s.40A(13)).")
    provisions_and_reserves: Rupees = Field(0, description="Provision for doubtful debts, and amounts put into reserves.")
    interest_before_use: Rupees = Field(0, description="Interest on a loan for an asset up to the day it was put to use (s.36(1)(iii)). Add it to the cost of the asset.")
    employer_nps: Rupees = Field(0, description="Employer's contribution to the employees' NPS.")
    employer_nps_salaries: Rupees = Field(0, description="Basic pay with dearness allowance of those employees. More than 14% of it is not allowed.")
    to_exempt_income: ExemptIncomeExpense | None = None
    other: Rupees = Field(0, description="Any other expense the law does not allow.")


class PropertyStockSold(Base):
    """Land or a building held as stock in trade and sold below its stamp duty value (s.43CA)."""
    price: Rupees = Field(description="As in the profit and loss account.")
    stamp_value: Rupees = Field(description="On the date of the agreement, if a part of the price had been paid through a bank by then; otherwise on the date of registration.")


class AddedIncome(Base):
    """Income of the business that is NOT in the profit and loss account."""
    liabilities_given_up: Rupees = Field(0, description="Loans of the trade, creditors or expenses claimed earlier that need not be paid any more, or were refunded (s.41(1)).")
    bad_debts_recovered: Rupees = Field(0, description="More recovered than was left after the earlier deduction (s.41(4)).")
    research_assets_sold: Rupees = Field(0, description="Up to the deduction allowed earlier (s.41(3)).")
    benefits_in_kind: Rupees = Field(0, description="Value of any benefit from the business, in cash or in kind (s.28(iv)).")
    not_competing: Rupees = Field(0, description="For not carrying on a business or not sharing know-how (s.28(va)).")
    compensation: Rupees = Field(0, description="For ending or changing an agency, management or business contract (s.28(ii)).")
    keyman_policy: Rupees = Field(0, description="Received under a keyman insurance policy, with bonus (s.28(vi)).")
    stock_turned_into_investment: Rupees = Field(0, description="Market value of stock on the day it was turned into a capital asset (s.28(via)).")
    specified_business_assets_sold: Rupees = Field(0, description="Received for assets on which s.35AD was allowed, or used for another purpose (s.28(vii), 35AD(7B)).")
    withdrawn_from_special_accounts: Rupees = Field(0, description="Misused or withdrawn from the accounts of s.33AB, 33ABA or the reserve of s.10AA.")
    property_sold: list[PropertyStockSold] = Field(default_factory=list)
    arms_length_increase: Rupees = Field(0, description="What is added to bring dealings with related parties to the arm's length price (s.92).")
    accounting_standards: Rupees = Field(0, description="Increase in profit under the ICDS, and by valuing stock with taxes (s.145A).")
    other: Rupees = 0


class SpreadExpense(Base):
    """An expense allowed in equal yearly parts."""
    kind: Literal["preliminary", "voluntary_retirement", "minerals"] = Field(description="preliminary: s.35D, a fifth a year from the start of the business or of the new unit; needs an audit report. voluntary_retirement: s.35DDA, a fifth a year. minerals: s.35E, a tenth a year from commercial production.")
    spent: Rupees = Field(description="Whole amount spent.")
    year_number: int = Field(ge=1, description="1 for the first year in which a part is allowed, 2 for the next, and so on.")
    project_cost: Rupees = Field(0, description="Needed for preliminary: cost of the fixed assets of the project. Not more than 5% of it counts.")
    income_from_mine: int | None = Field(None, description="Needed for minerals: income from the mine this year. The part allowed cannot be more; add what was not allowed in earlier years to other_deductions.")
    in_books: Rupees = Field(0, description="Part of it in this year's profit and loss account.")

    @model_validator(mode="after")
    def _check(self):
        if self.kind == "minerals" and self.income_from_mine is None:
            raise ValueError("income_from_mine is needed for minerals")
        return self


class Research(Base):
    """s.35 and 35CCC."""
    kind: Literal["own_research", "donation", "farm_extension"] = Field(description="own_research: revenue and capital (not land) spent on scientific research related to the business. donation: to an approved research association, university, college, company or national laboratory. farm_extension: a notified agricultural extension project. The new regime allows only own_research.")
    amount: Rupees
    in_books: Rupees = Field(0, description="Part of it in the profit and loss account.")


class AlsoAllowed(Base):
    """Deductions that are NOT in the profit and loss account, or only in part."""
    earlier_dues_now_paid: Rupees = Field(0, description="Dues disallowed in an earlier year u/s 43B and paid this year.")
    earlier_tds_now_paid: Rupees = Field(0, description="Expenses disallowed in an earlier year for want of TDS that was deposited this year: the amount that was disallowed.")
    research: list[Research] = Field(default_factory=list)
    spread: list[SpreadExpense] = Field(default_factory=list)
    tea_coffee_rubber_deposit: Rupees = Field(0, description="Deposited by the due date for the tea, coffee or rubber development account (s.33AB). Old regime only.")
    site_restoration_deposit: Rupees = Field(0, description="Deposited for site restoration by a producer of petroleum or natural gas (s.33ABA). Old regime only.")
    accounting_standards: Rupees = Field(0, description="Decrease in profit under the ICDS.")
    other: Rupees = 0
