"""Input for ITR-4 (SUGAM)."""
from datetime import date
from typing import Literal

from pydantic import Field, model_validator

from .business.presumptive_models import Presumptive
from .business.regime_option import RegimeOption
from .common import check_in_year
from .models import Taxpayer


class Itr4Taxpayer(Taxpayer):
    """A resident individual, Hindu undivided family or firm (not an LLP) with presumptive business income. `has_business_income` is not used, nor is
    `has_tds_194n_or_deferred_esop_tax`: TDS on cash withdrawals does not rule out ITR-4, and has_deferred_esop_tax asks for the other half.
    For a family or a firm, date_of_birth is the date it was formed and does not affect the tax."""
    status: Literal["individual", "huf", "firm"] = "individual"
    is_llp: bool = Field(False, description="A limited liability partnership. It cannot use presumptive income.")
    presumptive: Presumptive = Field(default_factory=Presumptive)
    regime_option: RegimeOption = Field(default_factory=RegimeOption)
    has_foreign_tax_relief: bool = Field(False, description="Claims relief u/s 90 or 91 for tax paid abroad.")
    has_deferred_esop_tax: bool = Field(False, description="Tax on shares from a start-up employer was put off, this year or earlier (s.191(2)).")
    has_other_business: bool = Field(False, description="Any business or profession whose profit is not presumptive, such as trading in F&O or shares, or a partner's share, interest or pay from a firm.")
    claims_deduction_for_units: bool = Field(False, description="Claims a deduction u/s 10AA, for the profits of certain businesses (s.80-IA to 80LA), for new employees, or for royalty on books or patents.")
    first_business_started_on: date | None = Field(None, description="Only if the taxpayer had business income for the first time ever this year: the day it started. Used for 234C interest.")

    @property
    def earns_business_income(self) -> bool:
        return True

    @model_validator(mode="after")
    def _check_start(self):
        check_in_year("first_business_started_on", self.first_business_started_on)
        return self
