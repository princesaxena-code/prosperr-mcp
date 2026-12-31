"""Input for minimum tax credit, foreign income, start-up shares, TDS details and disclosures."""
from typing import Literal

from pydantic import Field, field_validator, model_validator

from ..common import check_earlier
from ..models import Base, Deductions, Rupees

CREDIT_YEARS = tuple(f"{y}-{(y + 1) % 100:02d}" for y in range(2012, 2027))


class Itr2Deductions(Deductions):
    section_80qqb: Rupees = Field(0, description="Author's royalty on books that qualifies (up to 15% of the sale value, unless a lump sum). Include it in `other` income too. With spouse_income_5a, enter all of it: the deduction counts half.")
    section_80rrb: Rupees = Field(0, description="Resident inventor's royalty on a patent, if taxed at slab rates. Include it in `other` income too. With spouse_income_5a, enter all of it: the deduction counts half.")
    claim_royalties_despite_minimum_tax: bool = Field(False, description="80QQB and 80RRB can bring in minimum tax (s.115JC). They are left out if that makes this year's tax lower. Set this to claim them anyway: for the credit in later years, or because an earlier return of the year claimed them.")


class MinimumTaxCredit(Base):
    """Credit for alternate minimum tax paid in an earlier year and not used yet (Schedule AMTC)."""
    assessment_year: Literal[*CREDIT_YEARS]
    amount: Rupees

    @field_validator("assessment_year")
    @classmethod
    def _earlier(cls, year: str) -> str:
        return check_earlier(year)


class ForeignIncome(Base):
    """One source of income in one country on which tax was also paid there. Include the income in its usual place as well."""
    country: str
    kind: Literal["slab", "short_term_111A", "long_term_112", "long_term_112A"] = Field("slab", description="How the income is taxed in India. Foreign shares held for over two years: long_term_112.")
    income: Rupees = Field(description="In rupees, before the foreign tax (s.198), as included in this return.")
    tax_paid: Rupees = Field(description="Foreign tax in rupees (Rule 128), not above the treaty rate. Leave out disputed tax.")
    treaty_country: bool = Field(description="India has a tax treaty with the country (s.90). If not, s.91 applies.")


class RetirementAccounts(Base):
    """Retirement accounts abroad opened while living there (s.89A)."""
    income_accrued: Rupees = Field(0, description="Income of the accounts this year, whether or not withdrawn.")
    deferred: Rupees = Field(0, description="Part of it in the USA, UK or Canada for which Form 10-EE was filed on time: taxed on withdrawal.")
    withdrawn: Rupees = Field(0, description="Income put off in earlier years that is taxable now on withdrawal.")

    @model_validator(mode="after")
    def _check(self):
        if self.deferred > self.income_accrued:
            raise ValueError("deferred is part of income_accrued")
        return self


class StartupShares(Base):
    """Shares given by an eligible start-up (s.80-IAC) employer, on which tax can be paid later (s.191(2))."""
    value_taxed_this_year: Rupees = Field(0, description="Perquisite value given this year and included in gross_salary, if the shares are unsold and the job continues.")
    earlier_tax_now_due: Rupees = Field(0, description="Tax put off in an earlier year that became due this year: shares sold, job left, or the time limit over.")


class TdsDetails(Base):
    """How the TDS and TCS credit of this return is made up (Rule 37BA)."""
    deducted_this_year: Rupees = Field(0, description="Includes TDS on cash withdrawals (s.194N), which is not income and counts only for this year (s.198, Rule 37BA(3A)).")
    brought_forward: Rupees = Field(0, description="Credit of an earlier year whose income is taxed now.")
    from_others: Rupees = Field(0, description="Deducted in another person's name on income taxed here, such as a minor child's.")
    carried_forward: Rupees = Field(0, description="On income that will be taxed in a later year.")
    given_to_others: Rupees = Field(0, description="On income taxed in another person's hands.")

    @property
    def claimed(self) -> int:
        return self.deducted_this_year + self.brought_forward + self.from_others - self.carried_forward - self.given_to_others

    @model_validator(mode="after")
    def _check(self):
        if self.claimed < 0:
            raise ValueError("more TDS is given away or carried forward than there is")
        return self


class Disclosures(Base):
    """Facts the return must state. They do not change the tax."""
    director_in_company: bool = False
    held_unlisted_shares: bool = False
    has_foreign_assets: bool = Field(False, description="Assets, bank accounts, signing authority or employer shares abroad at any time in the calendar year in which the income year starts.")
