"""Input for ITR-2."""
from typing import Literal

from pydantic import Field, model_validator

from ..models import CommonFacts
from .loss_models import EarlierLoss
from .other_models import (Disclosures, ForeignIncome, Itr2Deductions, MinimumTaxCredit, RetirementAccounts, StartupShares,
                           TdsDetails)
from .sale_models import CryptoSale, Sale, WithdrawnExemption
from .shared_models import IncomeOfOthers, PassThrough, SpouseIncome
from .source_models import Itr2OtherSources


class Itr2Taxpayer(CommonFacts):
    """An individual or Hindu undivided family whose return is ITR-2. More than two houses: only two can be self_occupied; enter
    the others as let_out with the rent they could fetch as annual_rent. For a family, date_of_birth is not used."""
    status: Literal["individual", "huf"] = "individual"
    residence: Literal["resident", "not_ordinarily_resident", "non_resident"] = Field("resident", description="Use residential_status to work it out. Leave out foreign income unless `resident`: s.5 taxes the others on it only if it was received in India or came from a business run from India.")
    has_business_income: bool = False
    other_sources: Itr2OtherSources = Field(default_factory=Itr2OtherSources)
    deductions: Itr2Deductions = Field(default_factory=Itr2Deductions)
    sales: list[Sale] = Field(default_factory=list, description="Shares, funds, property, gold, bonds and any other asset sold.")
    withdrawn_exemptions: list[WithdrawnExemption] = Field(default_factory=list)
    crypto_sales: list[CryptoSale] = Field(default_factory=list)
    late_loss_allowed: bool = Field(False, description="The first return is late, but an order u/s 119(2)(b) allows the losses of the year to be carried forward.")
    losses_brought_forward: list[EarlierLoss] = Field(default_factory=list)
    income_of_others: list[IncomeOfOthers] = Field(default_factory=list, description="One entry for each person.")
    pass_through: list[PassThrough] = Field(default_factory=list)
    spouse_income_5a: SpouseIncome | None = Field(None, description="Only for couples married under the Portuguese Civil Code (Goa, Dadra and Nagar Haveli, Daman and Diu). Enter in tds_tcs only the taxpayer's half of the TDS on shared income.")
    minimum_tax_credits: list[MinimumTaxCredit] = Field(default_factory=list)
    foreign_income: list[ForeignIncome] = Field(default_factory=list)
    retirement_accounts_abroad: RetirementAccounts = Field(default_factory=RetirementAccounts)
    startup_shares: StartupShares = Field(default_factory=StartupShares)
    tds_details: TdsDetails | None = Field(None, description="Only if some TDS belongs to another year or person. tds_tcs is then worked out from it.")
    disclosures: Disclosures = Field(default_factory=Disclosures)

    @property
    def is_resident(self) -> bool:
        return self.residence != "non_resident"

    @model_validator(mode="after")
    def _check(self):
        years = [x.assessment_year for x in self.losses_brought_forward]
        if len(set(years)) < len(years):
            raise ValueError("give one entry of losses_brought_forward for each assessment year")
        if self.tds_details:
            if self.tds_tcs not in (0, self.tds_details.claimed):
                raise ValueError(f"tds_tcs does not agree with tds_details, which add up to {self.tds_details.claimed}")
            object.__setattr__(self, "tds_tcs", self.tds_details.claimed)
        return self
