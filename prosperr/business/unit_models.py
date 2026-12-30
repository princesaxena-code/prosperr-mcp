"""Input for deductions on the profits of certain units and businesses: s.10AA, 80-IA to 80-IE, 80JJA, 80JJAA and 80LA."""
from datetime import date
from typing import Literal

from pydantic import Field, model_validator

from ..models import Base, Rupees


class SezUnit(Base):
    """A unit in a special economic zone that exports (s.10AA)."""
    began_on: date = Field(description="Day it began to manufacture or provide services.")
    profit: Rupees = Field(description="Profit of the unit under the Act.")
    export_turnover: Rupees = Field(description="Brought into India in foreign exchange within six months of the year's end or the time allowed.")
    total_turnover: Rupees = Field(gt=0)
    put_into_reserve: Rupees = Field(0, description="From the eleventh year: credited to the Special Economic Zone Re-investment Reserve Account.")

    @model_validator(mode="after")
    def _check(self):
        if self.export_turnover > self.total_turnover:
            raise ValueError("export_turnover is a part of total_turnover")
        return self


class UnitProfit(Base):
    """A unit or business whose profit is deducted in full or in part."""
    kind: Literal["power", "telecom", "industrial_park", "sez_developer", "food_processing", "housing_project", "rental_housing", "north_east",
                  "biodegradable_waste", "ifsc_unit"] = Field(description="power, telecom, industrial_park: s.80-IA. sez_developer: s.80-IAB. food_processing: s.80-IB(11A), fruit, vegetables, meat, dairy and foodgrain handling. housing_project, rental_housing: s.80-IBA. north_east: s.80-IE. biodegradable_waste: s.80JJA. ifsc_unit: s.80LA.")
    profit: Rupees = Field(description="Profit of this unit alone, as if it were the only income since the first year of the claim, after its own earlier losses (s.80-IA(5)).")
    began_on: date = Field(description="Day it began to operate. For ifsc_unit, the day of the permission or registration. For a housing project, the day of approval.")
    claim_number: int = Field(ge=1, description="1 for the first year in which the deduction is claimed, 2 for the next, and so on.")
    completed_on: date | None = Field(None, description="Housing project: day of the completion certificate. null if it is still being built.")
    audit_report_filed: bool = Field(description="Form 10CCB (or the report of s.80LA) will be filed in time. Not needed for biodegradable_waste.")


class NewEmployees(Base):
    """New staff of one year, for s.80JJAA. Count only those paid up to Rs 25,000 a month, in a recognised provident fund whose pension part is not paid wholly
    by the Government, employed for 240 days (150 in clothing, footwear and leather) in that or the next year, and only if the total number of staff went up."""
    year_number: Literal[1, 2, 3] = Field(description="1 if they joined this year, 2 or 3 if one or two years before.")
    pay: Rupees = Field(description="Their pay in the year they joined, through a bank, without the employer's fund contributions and payments on leaving.")
