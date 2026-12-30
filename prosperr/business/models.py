"""Input for business and professional income in ITR-3."""
from typing import Literal

from pydantic import Field, model_validator

from ..models import Base, Rupees
from .asset_models import AssetBlock, PowerAsset
from .expense_models import AddedIncome, AlsoAllowed, EmployeesFundShare, NotAllowed, UnpaidDue


class TaxedElsewhere(Base):
    """Income in the profit and loss account that is not business income. Enter it under its own head as well, unless it is exempt."""
    salary: Rupees = 0
    house_property: Rupees = Field(0, description="Rent. Letting out a residential house is always house property income.")
    capital_gains: int = Field(0, description="Profit, or a loss as a negative number, on selling assets and investments.")
    dividend_and_interest: Rupees = Field(0, description="And any other income from other sources.")
    crypto_and_flat_rates: int = Field(0, description="Crypto (s.115BBH), patent royalty (s.115BBF), carbon credits (s.115BBG) and unexplained income (s.115BBE).")
    exempt: Rupees = Field(0, description="Farm income, and the share of a firm's profit (s.10(2A)).")
    presumptive_or_partner: int = Field(0, description="Profit of a business entered under presumptive or non_resident_businesses, and what was received from firms entered in firms.")
    expenses_for_them: Rupees = Field(0, description="Expenses in the profit and loss account for that income.")


class Business(Base):
    """One business or profession with its profit from the books. Trading in F&O is an ordinary business; buying and selling shares within the day is speculation."""
    name: str
    kind: Literal["business", "profession", "speculation", "specified"] = Field(description="business: includes futures and options on a recognised exchange (s.43(5)). speculation: settled without delivery, such as intraday share trading. specified: one of the businesses of s.35AD(8)(c), such as a cold chain, warehouse, hospital or hotel. If s.35AD is not claimed for any year, use business.")
    turnover: Rupees = Field(description="Sales, turnover or gross receipts. For F&O and intraday trading, the sum of all profits and losses without their signs, with premium received where it is not already in them.")
    net_profit: int = Field(description="Profit before tax as in the profit and loss account; a loss is negative. Without books, the profit worked out from receipts and expenses.")
    cash_over_5_percent: bool | None = Field(None, description="More than 5% of all receipts, or more than 5% of all payments, were in cash. Decides whether a business with a turnover above Rs 1 crore needs an audit.")
    named_profession: bool = Field(False, description="A profession of s.44AA(1): legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, film artist, authorised representative, company secretary or information technology.")
    depreciation_in_books: Rupees = Field(0, description="Depreciation in the profit and loss account. It is replaced by depreciation under the Act.")
    asset_blocks: list[AssetBlock] = Field(default_factory=list)
    power_assets: list[PowerAsset] = Field(default_factory=list)
    taxed_elsewhere: TaxedElsewhere = Field(default_factory=TaxedElsewhere)
    not_allowed: NotAllowed = Field(default_factory=NotAllowed)
    unpaid_dues: list[UnpaidDue] = Field(default_factory=list)
    employees_fund_shares: list[EmployeesFundShare] = Field(default_factory=list)
    added_income: AddedIncome = Field(default_factory=AddedIncome)
    also_allowed: AlsoAllowed = Field(default_factory=AlsoAllowed)
    crop: Literal["rubber", "coffee_cured", "coffee_roasted", "tea"] | None = Field(None, description="The taxpayer grows and processes it: only a part of the profit is business income and the rest is farm income (Rules 7A, 7B and 8).")
    own_farm_produce_used: Rupees = Field(0, description="Market value of other farm produce grown by the taxpayer and used in this business. It is taken off the profit (Rule 7). Enter the farm income in agricultural_income.")
    head_office_expenses: Rupees = Field(0, description="Non-residents: executive and general expenses of the head office abroad for this business, in the profit and loss account (s.44C).")

    @model_validator(mode="after")
    def _check(self):
        if self.named_profession and self.kind != "profession":
            raise ValueError("named_profession is for kind profession")
        if self.kind != "specified" and any(a.for_specified_business for b in self.asset_blocks for a in b.bought):
            raise ValueError("for_specified_business is only for assets of a business of kind specified")
        if self.crop and self.kind != "business":
            raise ValueError("crop is for kind business")
        return self


class FirmShare(Base):
    """What a partner gets from one firm or LLP. Leave it out of every business's net_profit."""
    name: str
    share_of_profit: Rupees = Field(0, description="Exempt (s.10(2A)). A share of the firm's loss is never the partner's loss.")
    interest: Rupees = 0
    pay: Rupees = Field(0, description="Salary, bonus, commission or remuneration.")
    not_allowed_to_firm: Rupees = Field(0, description="Part of the interest and pay that was not allowed to the firm u/s 40(b). It is not taxed again (s.28(v)).")
    expenses: Rupees = Field(0, description="The partner's own expenses to earn the interest and pay, such as interest on a loan for the capital.")
    firm_is_audited: bool = Field(description="The firm's accounts must be audited under any law. The partner's due date is then that of an audited business.")
    firm_has_transfer_pricing_report: bool = Field(False, description="The firm must file a report u/s 92E.")

    @model_validator(mode="after")
    def _check(self):
        if self.not_allowed_to_firm > self.interest + self.pay:
            raise ValueError("not_allowed_to_firm is a part of the interest and pay")
        return self


class AssociationShare(Base):
    """A member's share in the income of an association of persons or body of individuals (s.67A, 86)."""
    name: str
    share: int
    association_taxed_at: Literal["highest_rate", "ordinary_rates", "not_taxed"] = Field(description="highest_rate: the share is left out. ordinary_rates: it is counted, with relief at the average rate of tax. not_taxed: it is taxed here.")


class ClosedBusiness(Base):
    """Money received this year from a business that has closed (s.41(5), 176)."""
    received: Rupees = Field(description="Taxable under s.41(1), (3) or (4), or a professional receipt after closing (s.176(4)).")
    loss_of_last_year: Rupees = Field(0, description="Loss of the year it closed, not speculation, that is still unused. It can be set off without a time limit. Leave it out of losses_brought_forward.")


class Audit(Base):
    """What decides the due date, apart from the turnover."""
    required_by_other_law: bool = Field(False, description="The accounts must be audited under any other law.")
    transfer_pricing_report: bool = Field(False, description="International or specified domestic transactions with related parties: a report u/s 92E is needed.")
    left_44ad: bool = Field(False, description="s.44AD was used in one of the last five years, and the profit is now below it or the five-year bar is running (s.44AD(4)).")
    less_than_44ae: bool = Field(False, description="An owner of up to ten goods carriages who claims less profit from them than s.44AE presumes.")
    less_than_44bb: bool = Field(False, description="A non-resident in mineral oil services who claims less than the 10% of s.44BB, from the books.")
    royalty_through_office_in_india: bool = Field(False, description="A non-resident whose royalty or technical fees are earned through an office or fixed place in India, taxed on the profit in the books (s.44DA).")
    spouse_5a_firm_is_audited: bool = Field(False, description="Under the Portuguese Civil Code: the spouse is a partner in a firm whose accounts must be audited.")
    spouse_5a_firm_has_transfer_pricing_report: bool = False


class OldAllowance(Base):
    """What is left of one earlier year's unabsorbed depreciation, or of its loss of a specified business. Neither has a time limit."""
    assessment_year: str = Field(pattern=r"^(19|20)\d\d-\d\d$")
    amount: Rupees
    from_deductions_barred_in_new_regime: Rupees = Field(0, description="Part that came from additional depreciation, s.35AD or another deduction the new regime does not allow.")

    @model_validator(mode="after")
    def _check(self):
        if self.from_deductions_barred_in_new_regime > self.amount:
            raise ValueError("from_deductions_barred_in_new_regime is a part of the amount")
        return self


class SpecifiedLoss(OldAllowance):
    return_filed_on_time: bool

