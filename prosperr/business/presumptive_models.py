"""Input for income taxed on a presumptive basis: s.44AD, 44ADA, 44AE, and for non-residents s.44B, 44BB, 44BBA, 44BBC, 44BBD."""
from typing import Literal

from pydantic import Field, model_validator

from ..models import Base, Rupees


class _Receipts(Base):
    received_in_cash: Rupees = Field(description="Part received in cash, or by a cheque or draft that is not account payee.")
    declared_profit: Rupees | None = Field(None, description="Only if the taxpayer earned or declares more than the presumptive profit.")


class PresumptiveBusiness(_Receipts):
    """One business taxed u/s 44AD. Not for commission, brokerage or agency, nor for a profession named in s.44AA(1)."""
    name: str = Field(description="What the business does.")
    turnover: Rupees
    received_through_bank: Rupees = Field(description="Part of the turnover received by account payee cheque or draft, bank transfer, card, UPI or another electronic mode, in the year or before the due date of the return. What is still due counts in neither part.")

    @model_validator(mode="after")
    def _check(self):
        if self.received_through_bank + self.received_in_cash > self.turnover:
            raise ValueError("received_through_bank and received_in_cash are parts of the turnover")
        return self


class PresumptiveProfession(_Receipts):
    """One profession of s.44AA(1) taxed u/s 44ADA: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration,
    film artist, authorised representative, company secretary or information technology."""
    name: str
    receipts: Rupees = Field(description="Gross receipts of the year.")

    @model_validator(mode="after")
    def _check(self):
        if self.received_in_cash > self.receipts:
            raise ValueError("received_in_cash is a part of the receipts")
        return self


class GoodsCarriage(Base):
    """One goods vehicle u/s 44AE, owned or bought on hire purchase or instalments."""
    registration: str = Field(description="Any mark that tells the vehicles apart. The registration number is not needed.")
    gross_weight_kg: int = Field(gt=0, le=100000, description="Gross vehicle weight, or unladen weight if there is no other. The portal takes up to 100 tonnes.")
    months_owned: int = Field(ge=1, le=12, description="Months of the year in which it was owned, even for a part of the month.")
    declared_profit: Rupees | None = Field(None, description="Only if more was earned from it than the presumptive profit.")


class PartnersPay(Base):
    """A firm's payments to its partners. Only s.44AE lets a firm take them off presumptive income."""
    interest: Rupees = Field(0, description="Interest to partners that the partnership deed allows.")
    interest_rate_percent: float = Field(12, gt=0, description="The yearly simple interest rate it was paid at.")
    pay_of_working_partners: Rupees = Field(0, description="Salary, bonus and commission of working partners that the deed allows.")


class Presumptive(Base):
    """All income taxed on a presumptive basis."""
    businesses: list[PresumptiveBusiness] = Field(default_factory=list)
    professions: list[PresumptiveProfession] = Field(default_factory=list)
    goods_carriages: list[GoodsCarriage] = Field(default_factory=list)
    most_carriages_at_a_time: int | None = Field(None, ge=1, description="Needed if more than ten vehicles are listed: the most that were owned on any one day.")
    barred_from_44ad: bool = Field(False, description="In one of the five years before, the taxpayer left s.44AD after using it (s.44AD(4)).")
    earns_commission_or_brokerage: bool = Field(False, description="Any commission or brokerage income, such as that of an insurance agent.")
    runs_an_agency: bool = False
    partners_pay: PartnersPay = Field(default_factory=PartnersPay)

    @model_validator(mode="after")
    def _check(self):
        marks = [v.registration for v in self.goods_carriages]
        if len(set(marks)) < len(marks):
            raise ValueError("give each goods carriage once: add up its months")
        return self


class NonResidentBusiness(Base):
    """A non-resident's business taxed on a share of its receipts."""
    kind: Literal["ships", "cruise_ships", "aircraft", "mineral_oil", "electronics"] = Field(description="ships: s.44B. cruise_ships: s.44BBC. aircraft: s.44BBA. mineral_oil: services or plant on hire for oil exploration, s.44BB. electronics: services or technology for a notified electronics factory in India, s.44BBD.")
    receipts: Rupees = Field(description="Amounts the section counts, with demurrage and handling charges for ships.")
