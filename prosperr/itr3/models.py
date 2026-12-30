"""Input for ITR-3."""
from datetime import date

from pydantic import Field, model_validator

from ..business.models import AssociationShare, Audit, Business, ClosedBusiness, FirmShare, OldAllowance, SpecifiedLoss
from ..business.presumptive_models import NonResidentBusiness, Presumptive
from ..business.regime_option import RegimeOption
from ..business.unit_models import NewEmployees, SezUnit, UnitProfit
from ..common import check_in_year
from ..itr2.loss_models import EarlierLoss
from ..itr2.models import Itr2Taxpayer
from ..itr2.shared_models import IncomeOfOthers, SpouseIncome
from ..models import Rupees


class Itr3EarlierLoss(EarlierLoss):
    business: Rupees = Field(0, description="Loss of a business or profession, without speculation, specified business or depreciation. Lasts eight years, against any business income.")
    business_from_deductions_barred_in_new_regime: Rupees = Field(0, description="Part of it that came from s.35AD, additional depreciation, donations for research or another deduction the new regime does not allow.")
    speculation: Rupees = Field(0, description="Lasts four years, against speculation profit only.")

    @model_validator(mode="after")
    def _check_business(self):
        if self.business_from_deductions_barred_in_new_regime > self.business:
            raise ValueError("business_from_deductions_barred_in_new_regime is a part of business")
        return self


class Itr3IncomeOfOthers(IncomeOfOthers):
    business: int = Field(0, description="Profit or loss of a business that is taxed in the taxpayer's hands, such as the spouse's business to the extent it runs on money given by the taxpayer (s.64(1) Explanation 3).")


class Itr3SpouseIncome(SpouseIncome):
    business: int = Field(0, description="Business or professional income, or loss, after depreciation.")
    speculation: int = 0
    specified: int = 0


class Itr3Taxpayer(Itr2Taxpayer):
    """An individual or Hindu undivided family with business or professional income, or a partner in a firm. All other income goes in as for ITR-2.
    has_business_income is not used."""
    has_business_income: bool = True
    businesses: list[Business] = Field(default_factory=list, description="Each business with its profit from the books, or without books.")
    presumptive: Presumptive = Field(default_factory=Presumptive, description="Businesses taxed u/s 44AD, 44ADA or 44AE.")
    non_resident_businesses: list[NonResidentBusiness] = Field(default_factory=list)
    firms: list[FirmShare] = Field(default_factory=list, description="Firms and LLPs of which the taxpayer is a partner.")
    association_shares: list[AssociationShare] = Field(default_factory=list)
    closed_businesses: list[ClosedBusiness] = Field(default_factory=list)
    average_adjusted_income: Rupees | None = Field(None, description="Non-residents with head office expenses and a loss: average adjusted total income of the last three years (s.44C).")
    sez_units: list[SezUnit] = Field(default_factory=list)
    unit_profits: list[UnitProfit] = Field(default_factory=list)
    new_employees: list[NewEmployees] = Field(default_factory=list)
    new_employees_report_filed: bool = Field(False, description="The accountant's report in Form 10DA is filed in time (s.80JJAA).")
    money_kept_abroad: Rupees = Field(0, description="Only if the taxpayer chooses to pay the one-time tax of s.92CE(2A): money from a transfer price adjustment above Rs 1 crore that the related party abroad has not sent to India in time.")
    ifsc_unit_income: Rupees = Field(0, description="Part of the income that comes from a unit in an International Financial Services Centre, earned only in foreign exchange. Minimum tax on it is 9%.")
    royalty_in_business_income: Rupees = Field(0, description="Royalty on books or patents that is in the profit of a profession. Deductions u/s 80QQB and 80RRB count it.")
    audit: Audit = Field(default_factory=Audit)
    regime_option: RegimeOption = Field(default_factory=RegimeOption)
    first_business_started_on: date | None = Field(None, description="Only if the taxpayer had business income for the first time ever this year: the day it started. Used for 234C interest.")
    losses_brought_forward: list[Itr3EarlierLoss] = Field(default_factory=list)
    specified_losses_brought_forward: list[SpecifiedLoss] = Field(default_factory=list, description="Losses of businesses of s.35AD, against profit of such businesses only.")
    depreciation_brought_forward: list[OldAllowance] = Field(default_factory=list, description="Unabsorbed depreciation (Schedule UD).")
    income_of_others: list[Itr3IncomeOfOthers] = Field(default_factory=list)
    spouse_income_5a: Itr3SpouseIncome | None = None

    @property
    def earns_business_income(self) -> bool:
        """Any income or loss from a business or profession of the year. A partner's exempt share of profit alone is not."""
        return bool(self.businesses or self.presumptive.businesses or self.presumptive.professions or self.presumptive.goods_carriages
                    or self.non_resident_businesses or self.association_shares or self.closed_businesses or any(f.interest or f.pay for f in self.firms)
                    or any(x.business for x in self.income_of_others) or (self.spouse_income_5a and self.spouse_income_5a.business))

    @model_validator(mode="after")
    def _check_itr3(self):
        check_in_year("first_business_started_on", self.first_business_started_on)
        for name in ("specified_losses_brought_forward", "depreciation_brought_forward"):
            years = [x.assessment_year for x in getattr(self, name)]
            if len(set(years)) < len(years):
                raise ValueError(f"give one entry of {name} for each assessment year")
        return self
