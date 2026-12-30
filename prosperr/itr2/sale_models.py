"""Input for capital gains."""
from datetime import date
from typing import Literal

from pydantic import Field, model_validator

from ..common import check_in_year
from ..models import Base, Rupees

Term = Literal["short", "long"]
SHARES = ("listed_equity", "listed_security", "unlisted_shares")


class Improvement(Base):
    spent_on: date
    amount: Rupees

    @model_validator(mode="after")
    def _check(self):
        if self.spent_on < date(2001, 4, 1):
            raise ValueError("leave out improvements made before 1 Apr 2001 (s.55(1)(b)); fair_value_2001 covers them")
        return self


class Reinvestment(Base):
    """Money put into a new asset to save tax on the gain."""
    section: Literal["54", "54B", "54D", "54EC", "54F", "54G", "54GA", "115F"] = Field(description="54D, 54G and 54GA: land, buildings or machinery for an industrial undertaking, see industrial_undertaking of the sale. 54: a house sold, another house in India. 54B: farm land. 54EC: NHAI, REC or other notified bonds, for land or buildings. 54F: any other long-term asset sold, a house in India. 115F: non-resident Indian's foreign exchange asset, sold under special_section 115E.")
    spent: Rupees = Field(0, description="Spent on the new asset up to the filing date.")
    deposited: Rupees = Field(0, description="Put in the Capital Gains Account Scheme before filing and by the due date of the return (not for 54EC and 115F). A later deposit does not count.")
    bought_on: date | None = Field(None, description="Date the new asset was bought or the bonds were allotted. For a house that is built, the date it was or will be finished. Leave empty if only a deposit was made.")
    constructed: bool = Field(False, description="The new house is built, not bought: it must be finished after the sale and within 3 years of it.")
    two_houses: bool = Field(False, description="s.54 only: two houses bought. Allowed once in a lifetime, for a gain up to Rs 2 crore.")
    owned_more_than_one_house: bool = Field(False, description="s.54F: owned more than one other house on the date of sale. The exemption is then not allowed.")

    @model_validator(mode="after")
    def _check(self):
        if self.spent and not self.bought_on:
            raise ValueError("give bought_on for the new asset")
        if self.deposited and self.section in ("54EC", "115F"):
            raise ValueError("the Capital Gains Account Scheme does not cover this section")
        return self


class ForeignCurrency(Base):
    """Rule 115A rates, in rupees for one unit of the currency the shares were bought in."""
    average_rate_at_purchase: float = Field(gt=0, description="Average of the bank's buying and selling rates on the purchase date.")
    average_rate_at_sale: float = Field(gt=0, description="The same average on the sale date.")
    buying_rate_at_sale: float = Field(gt=0, description="Bank's buying rate on the sale date.")


class Treaty(Base):
    """Lower rate under a tax treaty (s.90). For non-residents only."""
    rate_percent: float = Field(ge=0, description="Rate under the treaty. 0 if India cannot tax it.")
    has_residency_certificate: bool = Field(description="Tax residency certificate held (s.90(4)). Needed for the treaty rate.")


class Sale(Base):
    """One sale, or one set of sales of the same kind and term taken as totals from a broker statement. The taxpayer's own share, if co-owned."""
    kind: Literal["listed_equity", "listed_security", "debt_fund_or_unlisted_bond", "land_or_building", "unlisted_shares",
                  "other_asset", "business_undertaking", "depreciated_asset"] = Field(description=(
        "listed_equity: equity share, equity fund or business trust unit, with securities transaction tax (STT) paid; also a taxable ULIP payout. "
        "listed_security: other listed securities, such as listed bonds, gold bonds or listed shares sold without STT. "
        "debt_fund_or_unlisted_bond: fund with over 65% in debt, bought on or after 1 Apr 2023, market-linked debenture, unlisted bond or debenture (s.50AA, always short-term). "
        "other_asset: gold, jewellery, foreign shares, gold and overseas funds, debt funds bought before 1 Apr 2023, and the rest. "
        "business_undertaking: slump sale (s.50B); sale_price is the fair value and cost the net worth. "
        "depreciated_asset: asset on which depreciation was claimed (s.50); cost is the written down value. "
        "Leave out gold bonds redeemed by RBI (for income_year 2026-27, only if held by the first buyer from issue to maturity) and city farm land acquired by the government, s.10(37): not taxed."))
    sold_on: date | None = Field(None, description="Sale date. For insurance money on a destroyed asset, the date it was received; for a joint development agreement, the date of the completion certificate (s.45(5A)). Leave empty only with `term`.")
    bought_on: date | None = Field(None, description="Date the taxpayer got the asset; allotment date for bonus and rights shares.")
    previous_owner_bought_on: date | None = Field(None, description="For a gift, inheritance or other case in s.49(1): when the previous owner bought it.")
    term: Term | None = Field(None, description="Only for totals from a broker statement, when single dates are not known.")
    sale_price: Rupees = Field(description="Amount received. For a joint development agreement, stamp value of the taxpayer's share plus cash. For company liquidation, amount received less the part taxed as dividend.")
    stamp_value: Rupees = Field(0, description="Land or building: value for stamp duty, on the agreement date if part of the price was paid by bank by then.")
    fair_value: Rupees = Field(0, description="Unlisted shares: fair market value under Rule 11UA (s.50CA).")
    became_stock_on: date | None = Field(None, description="The asset was turned into stock-in-trade of the taxpayer's business on this date, and the stock was sold this year (s.45(2)). sale_price is then the market value on this date, and sold_on the day the stock was sold. The rest of the price is business income: leave the market value as the cost in the business's net_profit. If only a part of the stock was sold, enter that part.")
    given_to_firm: bool = Field(False, description="The asset was put into a firm, or another association, in which the taxpayer is or became a partner or member (s.45(3)). sale_price is then the amount at which the firm's books record it, whatever it is worth. What a partner takes out of a firm when its partners change is taxed on the firm (s.45(4), 9B), not here.")
    industrial_undertaking: Literal["acquired_by_law", "moved_from_city", "moved_to_sez"] | None = Field(None, description="Land, building or machinery used in the taxpayer's industrial undertaking. acquired_by_law: land or building in use there for two years and taken by compulsory acquisition (s.54D). moved_from_city: sold because the undertaking moved from an urban area to one that is not urban (s.54G). moved_to_sez: the same to a special economic zone (s.54GA).")
    transfer_expenses: Rupees = Field(0, description="Brokerage, legal fees and the like. Not STT.")
    cost: Rupees = Field(0, description="Purchase price; the previous owner's for a gift or inheritance; 0 for bonus shares; the value taxed as salary for employee shares; the value taxed as a gift, if it was (s.49(4)). Less any home loan interest already claimed. For REIT or InvIT units, less money the trust paid back that was not taxed (s.48).")
    exempt_gain_taken_off_cost: Rupees = Field(0, description="If this asset saved tax on an earlier gain (54 or 54B) and is sold within 3 years: the gain that was exempt.")
    improvements: list[Improvement] = Field(default_factory=list)
    fair_value_2001: Rupees = Field(0, description="Got before 1 Apr 2001, by the taxpayer or previous owner: fair value on that date. For land or building, not above its stamp value then.")
    fair_value_2018: Rupees = Field(0, description="listed_equity got before 1 Feb 2018: highest price on 31 Jan 2018, for the quantity sold.")
    bought_back: bool = Field(False, description="Shares bought back by the company. For income_year 2025-26, sale_price is added to dividends and the cost becomes a capital loss (s.46A). For 2026-27, it is an ordinary capital gain (s.69).")
    promoter: bool = Field(False, description="bought_back in income_year 2026-27 only: the taxpayer is a promoter of the company, or of an unlisted one holds over 10% of the shares. Extra tax then applies (s.69(2)).")
    enhanced_compensation: bool = Field(False, description="Extra compensation ordered by a court for land acquired earlier (s.45(5)(b)). The cost is nil.")
    residential_house: bool = Field(False, description="The building was a residential house.")
    farm_land_used_two_years: bool = Field(False, description="Used for farming by the taxpayer or a parent for the 2 years before sale (s.54B).")
    loss_to_ignore: Rupees = Field(0, description="Loss not allowed because the units or shares were bought around a dividend or bonus date (s.94(7) and (8)).")
    reinvestments: list[Reinvestment] = Field(default_factory=list)
    foreign_currency: ForeignCurrency | None = Field(None, description="Non-resident, shares or debentures of an Indian company bought in foreign currency (s.48 first proviso). Not used for listed_equity or unlisted_shares held long-term (s.112A, 112(1)(c)(iii)), unless the unlisted shares are under 115E.")
    special_section: Literal["115AC", "115ACA", "115AD", "115E"] | None = Field(None, description=(
        "115AC: non-resident's bonds or GDRs bought in foreign currency. 115ACA: resident employee's GDRs of the employer. "
        "115AD: foreign portfolio investor. 115E: non-resident Indian's foreign exchange asset, if Chapter XII-A is chosen."))
    treaty: Treaty | None = None

    @model_validator(mode="after")
    def _check(self):
        if self.term:
            if self.kind in ("land_or_building", "business_undertaking") or self.improvements or self.reinvestments or self.fair_value_2001:
                raise ValueError("give the dates, not only the term")
        elif not self.sold_on or not (self.bought_on or self.kind in ("depreciated_asset", "debt_fund_or_unlisted_bond")):
            raise ValueError("give bought_on and sold_on, or the term for totals from a broker statement")
        check_in_year("sold_on", self.sold_on)
        if self.bought_on and self.sold_on and self.bought_on > self.sold_on:
            raise ValueError("bought_on is after sold_on")
        if self.previous_owner_bought_on and self.bought_on and self.previous_owner_bought_on > self.bought_on:
            raise ValueError("previous_owner_bought_on is after bought_on")
        if self.became_stock_on:
            if self.term or self.stamp_value or self.kind in ("depreciated_asset", "business_undertaking"):
                raise ValueError("became_stock_on needs dates, the market value in sale_price, and no stamp_value")
            if not self.bought_on or not self.bought_on <= self.became_stock_on <= self.sold_on:
                raise ValueError("became_stock_on is between bought_on and sold_on")
        if self.given_to_firm:
            if self.stamp_value or self.fair_value or self.bought_back or self.became_stock_on or self.enhanced_compensation or self.kind in ("depreciated_asset", "business_undertaking"):
                raise ValueError("given_to_firm: only the amount in the firm's books counts, in sale_price")
            if self.kind == "listed_equity":
                raise ValueError("shares given to a firm bear no securities transaction tax: enter them as listed_security")
        if self.industrial_undertaking and self.kind not in ("land_or_building", "depreciated_asset", "other_asset"):
            raise ValueError("industrial_undertaking is for land, buildings, machinery and plant")
        if self.enhanced_compensation and (self.cost or self.improvements or self.fair_value_2001):
            raise ValueError("the cost of enhanced compensation is nil (s.45(5))")
        if self.stamp_value and self.kind != "land_or_building" or self.fair_value and self.kind != "unlisted_shares":
            raise ValueError("stamp_value is for land_or_building and fair_value for unlisted_shares")
        if self.fair_value_2018 and self.kind != "listed_equity":
            raise ValueError("fair_value_2018 is for listed_equity")
        if self.bought_back and self.kind not in SHARES:
            raise ValueError("bought_back is for shares a company bought back from its shareholders")
        return self


class WithdrawnExemption(Base):
    """An earlier exemption that becomes taxable this year: Capital Gains Account money not used in time, or a new house, bonds or land sold too soon."""
    section: Literal["54", "54B", "54D", "54EC", "54F", "54G", "54GA", "115F"]
    amount: Rupees = Field(description="Gain that was exempt and is now taxable. For 54F, only the share for the money not used.")
    term: Term = Field("long", description="short only for an exemption u/s 54B on a short-term gain.")
    taxable_on: date

    @model_validator(mode="after")
    def _check(self):
        check_in_year("taxable_on", self.taxable_on)
        return self


class CryptoSale(Base):
    """Crypto, NFT or other virtual digital asset (s.115BBH). Enter each sale: a loss on one cannot reduce the gain on another."""
    sale_price: Rupees
    cost: Rupees = Field(0, description="Purchase price only. No other expense is allowed. For a gift, the value taxed as a gift.")
    sold_on: date | None = None

    @model_validator(mode="after")
    def _check(self):
        check_in_year("sold_on", self.sold_on)
        return self
