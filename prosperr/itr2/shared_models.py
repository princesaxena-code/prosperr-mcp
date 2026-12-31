"""Input for income that reaches the taxpayer through, or is shared with, someone else."""
from datetime import date
from typing import Literal

from pydantic import Field, model_validator

from ..common import check_in_year
from ..models import Base, Rupees
from .source_models import FlatRateIncome


class IncomeByHead(Base):
    """Income already worked out under each head. A loss is negative."""
    house_property: int = 0
    other_sources: int = Field(0, description="Interest and other income at slab rates, after expenses. Not dividend.")
    dividend: Rupees = 0
    short_term_slab: int = Field(0, description="Short-term gain taxed at slab rates.")
    short_term_111A: int = Field(0, description="Short-term gain on listed shares and equity funds (20%).")
    long_term_112: int = Field(0, description="Long-term gain on other assets (12.5%).")
    long_term_112A: int = Field(0, description="Long-term gain on listed shares and equity funds, before the Rs 1.25 lakh limit.")
    crypto: Rupees = 0
    flat_rate_income: list[FlatRateIncome] = Field(default_factory=list, description="Winnings and other income taxed at a flat rate.")
    arisen_on: date | None = Field(None, description="Used only for 234C interest on gains and dividends.")

    @model_validator(mode="after")
    def _check_date(self):
        check_in_year("arisen_on", self.arisen_on)
        return self


class IncomeOfOthers(IncomeByHead):
    """Income of one other person taxed in the taxpayer's hands (s.60 to 64). Leave out what a minor child earned by work or
    talent, and the income of a child with a disability u/s 80U."""
    whose: Literal["minor_child", "spouse", "sons_wife", "other"] = Field(description="other: a transfer that can be taken back (s.61) or of income alone (s.60), or property put into a Hindu undivided family.")
    salary: Rupees = Field(0, description="Spouse's pay from a concern where the taxpayer has 20% or more (s.64(1)(ii)), after its own deductions.")


class PassThrough(IncomeByHead):
    """Income from one fund or trust, as shown in Form 64B, 64C or 64F. Leave out the part it marks as exempt, and
    a loss on units of an investment fund held for less than 12 months (s.115UB(2))."""
    source: Literal["business_trust", "investment_fund", "securitisation_trust", "venture_capital_fund"]


class SpouseIncome(IncomeByHead):
    """The spouse's whole income other than salary, for couples under the Portuguese Civil Code (s.5A). Give the taxpayer's own
    income in full as well: the engine puts half of the total in this return."""
    race_horses: int = 0
    promoter_short_term_111A: Rupees = Field(0, description="From April 2026: the part of short_term_111A that the spouse gained as a promoter on a buy-back.")
    promoter_long_term_112: Rupees = Field(0, description="From April 2026: the part of long_term_112 that the spouse gained as a promoter on a buy-back.")
    promoter_long_term_112A: Rupees = Field(0, description="From April 2026: the part of long_term_112A that the spouse gained as a promoter on a buy-back.")
