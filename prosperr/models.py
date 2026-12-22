"""Taxpayer input. All amounts are whole rupees. No name or PAN is ever needed."""
from datetime import date
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

Rupees = Annotated[int, Field(ge=0)]
Disability = Literal["none", "disability", "severe"]


class Base(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Salary(Base):
    """One per employer (one per Form 16). If rent, city or basic pay changed during the
    year, split the employer into one entry per period so HRA is worked out correctly."""
    employer_category: Literal["central_government", "state_government", "psu", "other", "pensioner"] = "other"
    gross_salary: Rupees = Field(description="Form 16 Part B 1(d): s.17(1) salary + 17(2) perquisites + 17(3), before any exemption or deduction. Includes employer NPS contribution.")
    basic_plus_da: Rupees = Field(0, description="Basic + DA forming part of retirement benefits. Needed for HRA and the NPS percentage limits.")
    hra_received: Rupees = Field(0, description="HRA received, included in gross_salary. The engine works out the exemption.")
    rent_paid: Rupees = Field(0, description="Rent paid for the same period.")
    metro: bool = Field(False, description="Home is in Mumbai, Delhi, Kolkata or Chennai.")
    other_exempt_allowances_old_regime_only: Rupees = Field(0, description="Exempt amount of LTA and other s.10(14) allowances. Not HRA, unless only the final exempt HRA is known.")
    exempt_allowances_both_regimes: Rupees = Field(0, description="Exempt u/s 10 in both regimes, e.g. gratuity, leave encashment on retirement.")
    professional_tax: Rupees = Field(0, description="Professional tax paid. Old regime only.")
    employer_nps_80ccd2: Rupees = Field(0, description="Employer NPS contribution, also included in gross_salary.")
    entertainment_allowance: Rupees = Field(0, description="Included in gross_salary. Deductible only for government and PSU employees, old regime.")

    @model_validator(mode="after")
    def _check_salary(self):
        if self.hra_received and self.rent_paid and not self.basic_plus_da:
            raise ValueError("basic_plus_da is needed to work out the HRA exemption")
        if self.basic_plus_da + self.hra_received > self.gross_salary:
            raise ValueError("basic_plus_da + hra_received cannot exceed gross_salary")
        return self


class HouseProperty(Base):
    """The taxpayer's own share only, if co-owned."""
    kind: Literal["self_occupied", "let_out"]
    annual_rent: Rupees = Field(0, description="Gross annual value for let-out property.")
    unrealised_rent: Rupees = Field(0, description="Part of annual_rent that could not be recovered.")
    municipal_taxes_paid: Rupees = 0
    arrears_of_rent_received: Rupees = Field(0, description="Rent arrears or earlier unrealised rent received this year; 30% is deducted.")
    loan_interest: Rupees = Field(0, description="s.24(b) interest for the year, including 1/5th of pre-construction interest.")
    repairs_or_pre_1999_loan: bool = Field(False, description="True limits self-occupied interest to Rs 30,000.")

    @model_validator(mode="after")
    def _check(self):
        if self.kind == "self_occupied" and (self.annual_rent or self.municipal_taxes_paid):
            raise ValueError("a self-occupied property cannot have rent or municipal tax; use let_out")
        if self.kind == "let_out" and not self.annual_rent:
            raise ValueError("a let-out property needs annual_rent")
        if self.unrealised_rent > self.annual_rent:
            raise ValueError("unrealised_rent cannot exceed annual_rent")
        return self


class OtherSources(Base):
    savings_interest: Rupees = 0
    deposit_interest: Rupees = Field(0, description="FD/RD interest from banks, co-operative banks and post office.")
    dividend: Rupees = Field(0, description="Total dividend for the year.")
    dividend_by_period: list[Rupees] | None = Field(None, min_length=5, max_length=5, description="Dividend received up to 15 Jun, 16 Jun-15 Sep, 16 Sep-15 Dec, 16 Dec-15 Mar, 16-31 Mar. Used only for 234C interest.")
    family_pension: Rupees = 0
    other: Rupees = Field(0, description="Other normal-rate income, e.g. interest on income tax refund, bond interest.")

    @model_validator(mode="after")
    def _check_dividend(self):
        if self.dividend_by_period is not None and sum(self.dividend_by_period) != self.dividend:
            raise ValueError("dividend_by_period must add up to dividend")
        return self


class Deductions(Base):
    """Actual amounts paid; the engine applies the limits. Old regime unless stated."""
    section_80c: Rupees = Field(0, description="80C + 80CCC: EPF, PPF, ELSS, LIC, home loan principal, tuition etc.")
    section_80ccd1: Rupees = Field(0, description="Own NPS contribution claimed within the Rs 1.5 lakh limit.")
    section_80ccd1b: Rupees = Field(0, description="Additional own NPS contribution. Do not repeat in 80ccd1.")
    section_80d_self_family: Rupees = Field(0, description="Health insurance premium for self, spouse, children.")
    preventive_checkup_self_family: Rupees = 0
    medical_expense_self_family_senior: Rupees = Field(0, description="Medical expenses of a senior citizen (self or spouse) who has no health insurance.")
    self_family_has_senior: bool = Field(False, description="Spouse is 60 or older. The taxpayer's own age is handled automatically.")
    section_80d_parents: Rupees = Field(0, description="Health insurance premium for parents.")
    preventive_checkup_parents: Rupees = 0
    medical_expense_parents_senior: Rupees = Field(0, description="Medical expenses of senior citizen parents who have no health insurance.")
    parents_senior: bool = False
    section_80dd: Disability = Field("none", description="Dependant with a disability. Flat amount.")
    section_80u: Disability = Field("none", description="Taxpayer's own disability. Flat amount.")
    section_80ddb: Rupees = Field(0, description="Specified disease treatment cost, less any insurance or employer reimbursement.")
    section_80ddb_patient_senior: bool = False
    section_80e: Rupees = Field(0, description="Education loan interest.")
    section_80ee: Rupees = Field(0, description="Home loan interest beyond the s.24(b) limit; loan sanctioned 1 Apr 2016 to 31 Mar 2017.")
    section_80eea: Rupees = Field(0, description="Home loan interest beyond the s.24(b) limit; loan sanctioned 1 Apr 2019 to 31 Mar 2022.")
    section_80eeb: Rupees = Field(0, description="Electric vehicle loan interest; loan sanctioned 1 Apr 2019 to 31 Mar 2023.")
    donations_80g_100_no_limit: Rupees = Field(0, description="80G donations, 100%, no qualifying limit, e.g. PM National Relief Fund. Leave out cash donations above Rs 2,000 in all 80G fields.")
    donations_80g_50_no_limit: Rupees = 0
    donations_80g_100_with_limit: Rupees = 0
    donations_80g_50_with_limit: Rupees = Field(0, description="80G donations, 50%, with qualifying limit, e.g. most charitable trusts.")
    rent_paid_80gg: Rupees = Field(0, description="Rent paid when no HRA is received.")
    section_80gga: Rupees = Field(0, description="Donations for scientific research or rural development, not in cash above Rs 2,000.")
    section_80ggc: Rupees = Field(0, description="Political party contributions, not in cash.")
    section_80cch: Rupees = Field(0, description="Agniveer Corpus Fund. Allowed in both regimes.")

    @model_validator(mode="after")
    def _check_home_loan(self):
        if self.section_80ee and self.section_80eea:
            raise ValueError("only one of 80EE and 80EEA can be claimed")
        return self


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
    ltcg_112a: Rupees = Field(0, description="Net long-term gain on listed shares or equity mutual funds (s.112A). ITR-1 allows up to Rs 1.25 lakh, tax free.")
    has_other_capital_gains_or_losses: bool = Field(False, description="Any other capital gain, or any capital loss.")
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
