"""Facts about payments from an employer that the engine works out by itself. All amounts are whole rupees."""
from typing import Literal

from pydantic import Field, model_validator

from .base import Base, Rupees

Months = Field(0, ge=0, le=11, description="Months of service beyond the completed years.")


class GratuityReceived(Base):
    received: Rupees
    under_gratuity_act: bool = Field(description="Paid under the Payment of Gratuity Act, 1972 (most private employers with ten or more workers).")
    monthly_salary: Rupees = Field(description="Basic + DA. Under the 1972 Act: the last drawn. Otherwise: the average of the ten months before the month of leaving, with DA only if it counts for retirement benefits.")
    years: int = Field(ge=0, description="Completed years of service.")
    extra_months: int = Months
    under_government_rules: bool = Field(False, description="An employee of a local authority or under pension rules like the government's: all of it is exempt.")


class LeavePaid(Base):
    received: Rupees = Field(description="Paid for unused earned leave at retirement or on leaving. Leave cashed while still in the job is ordinary salary: do not enter it here.")
    monthly_salary: Rupees = Field(description="Average basic + DA of the ten months before leaving.")
    days_unused: int = Field(ge=0, description="Days of earned leave left on leaving.")
    years: int = Field(ge=0, description="Completed years of service with this employer.")


class CommutedPension(Base):
    received: Rupees = Field(description="Lump sum taken in place of a part of the pension.")
    value_of_whole_pension: Rupees = Field(0, description="What the lump sum would be if the whole pension were given up, from the fund's table.")
    got_gratuity: bool = Field(False, description="The employee also got a gratuity.")
    wholly_exempt: bool = Field(False, description="Paid by a local authority or a corporation set up by an Act, or from a pension fund of an insurer (s.10(23AAB)).")

    @model_validator(mode="after")
    def _check(self):
        if not self.wholly_exempt and self.received > self.value_of_whole_pension > 0:
            raise ValueError("received cannot be more than value_of_whole_pension")
        return self


class RetrenchmentPaid(Base):
    """Compensation to a workman under the Industrial Disputes Act, 1947."""
    received: Rupees
    fifteen_days_average_pay: Rupees = Field(0, description="Fifteen days' average pay, as the Industrial Disputes Act counts it.")
    years: int = Field(0, ge=0, description="Completed years of continuous service.")
    extra_months: int = Months
    approved_scheme: bool = Field(False, description="Paid under a scheme that the Central Government approved: all of it is exempt.")


class RetirementBenefits(Base):
    """Payments on retirement or leaving, as received. All of them are also inside gross_salary. The engine works out the exempt part."""
    gratuity: GratuityReceived | None = None
    gratuity_exempt_earlier: Rupees = Field(0, description="Gratuity that was exempt in earlier years, from any employer.")
    leave_encashment: LeavePaid | None = None
    leave_encashment_exempt_earlier: Rupees = Field(0, description="The same for leave encashment.")
    commuted_pension: CommutedPension | None = None
    retrenchment: RetrenchmentPaid | None = None
    voluntary_retirement: Rupees = Field(0, description="Received under a voluntary retirement scheme that meets the conditions in the Income-tax Rules.")
    voluntary_retirement_exempt_earlier: bool = Field(False, description="An amount for voluntary retirement was exempt in any earlier year. It is exempt only once.")

    @property
    def received(self) -> int:
        return sum(x.received for x in (self.gratuity, self.leave_encashment, self.commuted_pension, self.retrenchment) if x) + self.voluntary_retirement


class EmployerFunds(Base):
    """What all employers together put into provident fund, NPS and an approved superannuation fund: above Rs 7.5 lakh a year it is taxed as
    salary (s.17(2)(vii)), and so is the later income on that excess (s.17(2)(viia), Rule 3B). Needed only if they put in more than that, now or
    in a year since April 2020."""
    contributed: Rupees = Field(description="All employers together, this year. With the NPS contribution that is in employer_nps_80ccd2.")
    already_in_gross_salary: Rupees = Field(0, description="Part of the excess and of its income that the Forms 16 already count as a perquisite. An employer knows only its own part.")
    earlier_excess: Rupees = Field(0, description="Contributions above Rs 7.5 lakh in earlier years since April 2020, added up.")
    earlier_income_taxed: Rupees = Field(0, description="Income on such excess that was taxed in earlier years, added up.")
    income_of_year: Rupees = Field(0, description="Interest and the like credited to these funds this year.")
    opening_balance: Rupees = Field(0, description="Balance of these funds on the first day of the year.")
    closing_balance: Rupees = Field(0, description="Balance on the last day of the year.")


class EarlierYear(Base):
    """An earlier year for Form 10E. Its tax is entered, as each year had its own rates."""
    amount: Rupees = Field(0, description="arrears only: the part that belongs to this year.")
    total_income: Rupees = Field(description="Total income of that year, as assessed.")
    tax: Rupees = Field(0, description="arrears only: tax on it, with surcharge and cess.")
    tax_with_addition: Rupees = Field(description="Tax, with surcharge and cess, if the total income had also held the addition. arrears: `amount`. Otherwise an equal share of the payment for each year entered.")


class LateSalary(Base):
    """A payment that pushes one year's income into higher rates (s.89, Rule 21A). Form 10E (Form 39 from April 2026) must be filed too."""
    kind: Literal["arrears", "gratuity", "compensation", "commuted_pension"] = Field(description="arrears: salary or family pension of other years. compensation: for losing a job after 3 years of service, with 3 more years left in the term.")
    amount: Rupees = Field(description="The part that is taxed this year. It is also inside gross_salary or family_pension.")
    of_family_pension: bool = False
    years_of_service: int = Field(0, ge=0, description="gratuity only.")
    earlier_years: list[EarlierYear] = Field(description="arrears: each year the money belongs to. gratuity: the 2 years before this one for 5 to 15 years of service, the 3 before it for 15 or more. Otherwise: the 3 years before this one.")

    @model_validator(mode="after")
    def _check(self):
        if self.kind == "arrears":
            if sum(y.amount for y in self.earlier_years) != self.amount:
                raise ValueError("the amounts of earlier_years must add up to amount")
        elif len(self.earlier_years) != self.years_needed:
            raise ValueError(f"{self.kind} needs {self.years_needed} earlier_years")
        if self.of_family_pension and self.kind != "arrears":
            raise ValueError("of_family_pension is for arrears")
        return self

    @property
    def years_needed(self) -> int:
        if self.kind != "gratuity":
            return 3
        return 0 if self.years_of_service < 5 else 2 if self.years_of_service < 15 else 3
