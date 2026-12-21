"""Taxpayer input. All amounts are whole rupees. No name or PAN is ever needed."""
from datetime import date
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

Rupees = Annotated[int, Field(ge=0)]


class Base(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Salary(Base):
    """One per employer (one per Form 16)."""
    gross_salary: Rupees = Field(description="Form 16 Part B 1(d): s.17(1) salary + 17(2) perquisites + 17(3), before any exemption or deduction. Includes employer NPS contribution.")
    basic_plus_da: Rupees = Field(0, description="Basic + DA forming part of retirement benefits. Needed only for the NPS percentage limits.")
    exempt_allowances_old_regime_only: Rupees = Field(0, description="Exempt u/s 10 only in the old regime, e.g. HRA, LTA. The exempt amount, not the amount received.")
    exempt_allowances_both_regimes: Rupees = Field(0, description="Exempt u/s 10 in both regimes, e.g. gratuity, leave encashment on retirement.")
    professional_tax: Rupees = Field(0, description="Professional tax paid. Old regime only.")
    employer_nps_80ccd2: Rupees = Field(0, description="Employer NPS contribution, also included in gross_salary.")
    government_employer: bool = False


class HouseProperty(Base):
    """The taxpayer's own share only, if co-owned."""
    kind: Literal["self_occupied", "let_out"]
    annual_rent: Rupees = Field(0, description="Gross annual value for let-out property.")
    municipal_taxes_paid: Rupees = 0
    loan_interest: Rupees = Field(0, description="s.24(b) interest for the year, including 1/5th of pre-construction interest.")
    repairs_or_pre_1999_loan: bool = Field(False, description="True limits self-occupied interest to Rs 30,000.")

    @model_validator(mode="after")
    def _check(self):
        if self.kind == "self_occupied" and (self.annual_rent or self.municipal_taxes_paid):
            raise ValueError("a self-occupied property cannot have rent or municipal tax; use let_out")
        return self


class OtherSources(Base):
    savings_interest: Rupees = 0
    deposit_interest: Rupees = Field(0, description="FD/RD interest from banks, co-operative banks and post office.")
    dividend: Rupees = 0
    family_pension: Rupees = 0
    other: Rupees = Field(0, description="Other normal-rate income, e.g. interest on income tax refund, bond interest.")


class Deductions(Base):
    """Actual amounts paid; the engine applies the limits. Old regime unless stated."""
    section_80c: Rupees = Field(0, description="80C + 80CCC: EPF, PPF, ELSS, LIC, home loan principal, tuition etc.")
    section_80ccd1: Rupees = Field(0, description="Own NPS contribution claimed within the Rs 1.5 lakh limit.")
    section_80ccd1b: Rupees = Field(0, description="Additional own NPS contribution. Do not repeat in 80ccd1.")
    section_80d_self_family: Rupees = Field(0, description="Self, spouse, children. Include at most Rs 5,000 of preventive check-up across both 80D fields.")
    self_family_has_senior: bool = Field(False, description="Spouse is 60 or older. The taxpayer's own age is handled automatically.")
    section_80d_parents: Rupees = 0
    parents_senior: bool = False
    section_80e: Rupees = Field(0, description="Education loan interest.")
    section_80cch: Rupees = Field(0, description="Agniveer Corpus Fund. Allowed in both regimes.")
    other_eligible_old_regime: dict[Literal["80DD", "80DDB", "80EE", "80EEA", "80EEB", "80G", "80GG", "80GGA", "80GGC", "80U"], Rupees] = Field(
        default_factory=dict, description="Final ELIGIBLE amounts, with section limits already applied. The engine does not check these.")


class TaxPayment(Base):
    paid_on: date
    amount: Rupees


class Taxpayer(Base):
    date_of_birth: date
    filing_date: date = Field(description="Date the original return was or will be filed.")
    resident_ordinarily: bool = Field(True, description="Resident and ordinarily resident.")
    salaries: list[Salary] = Field(default_factory=list)
    house_properties: list[HouseProperty] = Field(default_factory=list)
    other_sources: OtherSources = Field(default_factory=OtherSources)
    agricultural_income: Rupees = 0
    deductions: Deductions = Field(default_factory=Deductions)
    has_capital_gains: bool = Field(False, description="Any capital gain or loss in the year, including exempt LTCG u/s 112A.")
    has_business_income: bool = False
    has_foreign_assets_or_income: bool = False
    is_company_director: bool = False
    held_unlisted_shares: bool = False
    has_brought_forward_loss: bool = False
    has_lottery_or_other_special_rate_income: bool = False
    has_tds_194n_or_deferred_esop_tax: bool = False
    tds_tcs: Rupees = Field(0, description="Total TDS + TCS claimed (salary and other).")
    advance_tax: list[TaxPayment] = Field(default_factory=list, description="Challans paid 1 Apr 2025 to 31 Mar 2026.")
    self_assessment_tax: list[TaxPayment] = Field(default_factory=list, description="Challans paid from 1 Apr 2026 up to filing.")
    relief_section_89: Rupees = Field(0, description="Arrears relief from Form 10E.")
