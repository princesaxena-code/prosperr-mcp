"""Input for other sources beyond those of ITR-1."""
from datetime import date
from typing import Literal

from pydantic import Field, model_validator

from ..common import check_in_year
from ..models import Base, OtherSources, Rupees
from .sale_models import Treaty

FLAT_RATE = {  # what each one is; the rates are in the rules file under special_rates
    "lottery": "winnings from lottery, betting, card games, horse racing bets or TV quizzes, before TDS (s.115BB)",
    "online_games": "net winnings from online games under Rule 133 (s.115BBJ)",
    "unexplained": "unexplained cash credit, investment, money or spending (s.68 to 69D, 115BBE)",
    "patent": "royalty of a resident inventor on a patent developed and registered in India, if this rate is opted for in Form 3CFA by the due date (s.115BBF)",
    "carbon_credits": "sale of carbon credits (s.115BBG)",
    "gdr_dividend": "resident employee's dividend on employer GDRs bought in foreign currency (s.115ACA)",
    "dividend_115A": "non-resident's dividend. Enter ordinary dividend under `dividend` instead: it is moved here",
    "dividend_ifsc": "non-resident's dividend from a unit in an International Financial Services Centre",
    "interest_foreign_currency": "non-resident's interest from the government or an Indian concern on foreign currency loans",
    "interest_infrastructure_fund": "non-resident's interest from an infrastructure debt fund (s.194LB)",
    "interest_194LC": "non-resident's interest under s.194LC at 5%",
    "interest_194LC_4": "the same at 4% (first proviso)",
    "interest_194LC_9": "the same at 9% (second proviso)",
    "interest_194LD": "non-resident's interest on rupee bonds or government securities (s.194LD)",
    "interest_business_trust": "non-resident's interest passed on by a business trust (s.194LBA)",
    "dividend_business_trust": "non-resident's dividend passed on by a business trust (s.194LBA)",
    "units_foreign_currency": "non-resident's income from mutual fund units bought in foreign currency",
    "royalty_or_technical_fees": "non-resident's royalty or technical fees from the government or an Indian concern",
    "interest_115AC": "non-resident's interest on bonds bought in foreign currency (s.115AC)",
    "dividend_115AC": "non-resident's dividend on GDRs bought in foreign currency (s.115AC)",
    "fpi_income": "foreign portfolio investor's income from securities other than dividend (s.115AD)",
    "fpi_interest_194LD": "foreign portfolio investor's interest under s.194LD",
    "fpi_dividend": "foreign portfolio investor's dividend (s.115AD)",
    "sportsperson_or_entertainer": "non-resident foreign sportsperson's or entertainer's receipts in India (s.115BBA)",
    "nri_investment_income": "non-resident Indian's income from foreign exchange assets, if Chapter XII-A is chosen (s.115E)",
}
RESIDENT_ONLY = ("patent", "gdr_dividend")
INDIVIDUAL_ONLY = ("patent", "gdr_dividend", "sportsperson_or_entertainer", "nri_investment_income",  # s.115BBF, 115ACA, 115BBA, 115C
                   "fpi_income", "fpi_interest_194LD", "fpi_dividend")  # FA 2026 s.2(4) table row 2 gives a family no surcharge rate
ANYONE = ("lottery", "online_games", "unexplained", "carbon_credits")


class FlatRateIncome(Base):
    kind: Literal[*FLAT_RATE] = Field(description="; ".join(f"{k}: {v}" for k, v in FLAT_RATE.items()))
    amount: Rupees = Field(description="Gross: no expense can be deducted.")
    received_on: date | None = Field(None, description="Used only for 234C interest on winnings and dividends.")
    treaty: Treaty | None = None


class Gift(Base):
    """Money or property received free or too cheaply (s.56(2)(x)). Leave out what came from a relative, on the taxpayer's own
    marriage, under a will, or from another source the section exempts."""
    kind: Literal["money", "land_or_building", "other_property"] = Field(description="other_property: shares, jewellery, paintings, bullion, crypto and the like.")
    value: Rupees = Field(description="Amount of money; stamp value of land or building; fair market value of other property.")
    paid: Rupees = Field(0, description="What the taxpayer paid for the property.")

    @model_validator(mode="after")
    def _check(self):
        if self.kind == "money" and self.paid:
            raise ValueError("money received for something in return is not a gift")
        return self


class InsurancePayout(Base):
    """Life insurance payout that s.10(10D) does not exempt, such as from a policy of 2023 or later with premium above Rs 5 lakh a year. Not ULIPs: those are a Sale."""
    received: Rupees
    premiums_paid: Rupees = Field(description="All premiums paid on the policy, less those claimed as a deduction and those already set against an earlier payout.")


class TrustRepayment(Base):
    """Money a REIT or InvIT paid back to its unit holder this year, other than interest, dividend, rent and income already taxed
    (s.56(2)(xii)). Taxed only once the total goes above the issue price. One entry for each trust."""
    repaid_so_far: Rupees = Field(description="All such money on these units, this year and earlier, including what earlier holders of the units got.")
    issue_price: Rupees = Field(description="Price at which the trust issued these units, not the price paid on the stock exchange.")
    taxed_earlier: Rupees = Field(0, description="Part already taxed under this rule in earlier years.")


class TreatyIncome(Base):
    """A non-resident's ordinary income for which a tax treaty sets a limit. Taxed at the treaty's rate or at slab rates,
    whichever costs less (s.90(2)). Do not enter it anywhere else."""
    kind: Literal["interest", "machinery_rent", "other"] = Field(description="interest: on Indian bank accounts and deposits (NRO), bonds and the like. Leave out interest on NRE accounts, which is exempt.")
    amount: Rupees = Field(description="Before TDS.")
    treaty: Treaty


class EarlyProvidentFund(Base):
    """Recognised provident fund withdrawn before five years of service (s.111). Use the employer's or trust's year-wise statement."""
    income: Rupees = Field(description="Amount that becomes taxable, added up for all years.")
    tax: Rupees = Field(description="Extra tax for those years, as if the fund had not been recognised.")


class Itr2OtherSources(OtherSources):
    interest_paid_to_earn_dividend: Rupees = Field(0, description="Interest on a loan used to buy the shares or units. Allowed up to 20% of the dividend for income_year 2025-26, and not at all for 2026-27.")
    other_expenses: Rupees = Field(0, description="Expenses spent only to earn the interest or `other` income, such as collection charges.")
    machinery_rent: Rupees = Field(0, description="Rent from machinery, plant or furniture, or from a building let together with them.")
    machinery_rent_expenses: Rupees = Field(0, description="Repairs, insurance and depreciation on them.")
    compensation_interest: Rupees = Field(0, description="Interest on compensation or enhanced compensation for land taken by the government, in the year received. Half is deducted.")
    compensation_under_2013_act: bool = Field(False, description="The land was taken by an award or agreement under the Right to Fair Compensation Act, 2013, other than its section 46. For income_year 2026-27 this interest, and the gain on the land, are then exempt: leave the gain out of sales.")
    race_horse_receipts: Rupees = Field(0, description="Prize money of the taxpayer's own race horses.")
    race_horse_expenses: Rupees = 0
    gifts: list[Gift] = Field(default_factory=list)
    insurance_payouts: list[InsurancePayout] = Field(default_factory=list)
    trust_repayments: list[TrustRepayment] = Field(default_factory=list)
    provident_fund_withdrawn_early: EarlyProvidentFund | None = None
    treaty_income: list[TreatyIncome] = Field(default_factory=list)
    flat_rate_income: list[FlatRateIncome] = Field(default_factory=list)

    @model_validator(mode="after")
    def _check_expenses(self):
        if self.machinery_rent_expenses and not self.machinery_rent:
            raise ValueError("machinery_rent_expenses need machinery_rent")
        for x in self.flat_rate_income:
            check_in_year("received_on", x.received_on)
        return self
