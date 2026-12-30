"""Input for depreciation (s.32), assets sold out of a block (s.50) and capital spent on a specified business (s.35AD)."""
from datetime import date
from typing import Literal

from pydantic import Field, model_validator

from ..common import RULES, check_in_year, to_date
from ..models import Base, Rupees


class AssetBought(Base):
    cost: Rupees = Field(description="Actual cost, less any GST credit and subsidy, plus interest up to the day it was put to use.")
    paid_in_cash: Rupees = Field(0, description="Part of the cost paid to one person in one day in cash above Rs 10,000, or by a cheque that is not account payee. It never counts as cost (s.43(1)).")
    put_to_use_on: date | None = Field(description="null if it was not put to use by the end of the year: there is no depreciation on it yet.")
    new_plant_of_manufacturer: bool = Field(False, description="New machinery or plant of a manufacturer or power producer, not used by anyone before, and not an office appliance, vehicle, ship or aircraft, nor kept in an office or house. It gets additional depreciation in the old regime (s.32(1)(iia)).")
    for_specified_business: bool = Field(False, description="Capital asset (not land or goodwill) of a specified business for which s.35AD is chosen. In the old regime its whole cost is deducted at once; the new regime gives depreciation instead.")

    @model_validator(mode="after")
    def _check(self):
        check_in_year("put_to_use_on", self.put_to_use_on)
        if self.paid_in_cash > self.cost:
            raise ValueError("paid_in_cash is a part of the cost")
        if self.new_plant_of_manufacturer and self.for_specified_business:
            raise ValueError("an asset on which s.35AD is claimed cannot also have additional depreciation")
        return self

    @property
    def allowed_cost(self) -> int:
        return self.cost - self.paid_in_cash

    @property
    def full_rate(self) -> bool:
        """Used for 180 days or more in the year."""
        return (to_date(RULES["fy_end"]) - self.put_to_use_on).days + 1 >= RULES["depreciation"]["days_for_full_rate"]


class AssetSold(Base):
    amount: Rupees = Field(description="Price, insurance or scrap value received or due.")
    stamp_value: Rupees = Field(0, description="Only for a building: its value for stamp duty (s.50C).")
    selling_expenses: Rupees = 0
    sold_on: date | None = Field(None, description="Used only for 234C interest on a gain.")

    @model_validator(mode="after")
    def _check(self):
        check_in_year("sold_on", self.sold_on)
        return self


class AssetBlock(Base):
    """All assets of one kind with one rate, in one business."""
    kind: Literal["building", "furniture", "plant", "ship", "intangible"] = Field(description="Never land, nor goodwill. intangible: know-how, patents, copyrights, trademarks, licences, franchises and the like.")
    rate_percent: Literal[5, 10, 15, 20, 25, 30, 40, 45] = Field(description="Appendix I. Buildings: 5 residential, 10 others, 40 temporary. Furniture 10. Plant 15; cars 15 (30 if bought and used 23 Aug 2019 to 31 Mar 2020); buses, lorries and taxis on hire 30 (45 for that window); computers, books, aircraft, solar, wind and pollution control 40; moulds 30. Ships 20. Intangibles 25.")
    opening_value: Rupees = Field(0, description="Written down value on the first day of the year. After years of presumptive income, take off the depreciation of those years.")
    bought: list[AssetBought] = Field(default_factory=list)
    sold: list[AssetSold] = Field(default_factory=list)
    nothing_left: bool = Field(False, description="No asset of the block was left at the end of the year. What is left of its value is then a short-term capital loss, not depreciation.")
    business_use_percent: int = Field(100, ge=0, le=100, description="Less than 100 if the assets are partly for private use (s.38(2)).")
    new_plant_of_last_year: Rupees = Field(0, description="Cost of new manufacturing plant used for less than 180 days last year: the other half of its additional depreciation is due this year.")

    @model_validator(mode="after")
    def _check(self):
        if self.kind != "building" and any(s.stamp_value for s in self.sold):
            raise ValueError("stamp_value is for buildings only")
        if self.nothing_left and not self.sold:
            raise ValueError("nothing_left needs the sale in sold, even for a price of 0")
        rates = {"building": (5, 10, 40), "furniture": (10,), "plant": (15, 30, 40, 45), "ship": (20,), "intangible": (25,)}
        if self.rate_percent not in rates[self.kind]:
            raise ValueError(f"the rate for {self.kind} is one of {rates[self.kind]}")
        return self


class PowerAsset(Base):
    """An asset of a power producer that chose straight-line depreciation (s.32(1)(i), Appendix IA)."""
    cost: Rupees
    rate_percent: float = Field(gt=0, le=100, description="From Appendix IA.")
    depreciation_so_far: Rupees = Field(0, description="Allowed in all earlier years.")
    used_for_less_than_180_days: bool = Field(False, description="Bought this year and used for less than 180 days.")
    sold_for: Rupees | None = Field(None, description="If sold, scrapped or destroyed in the year: the price with any scrap value.")
    first_used_this_year: bool = False
