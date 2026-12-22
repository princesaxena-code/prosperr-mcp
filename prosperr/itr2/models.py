"""Input for ITR-2."""
from typing import Literal

from pydantic import Field

from ..models import CommonFacts

# Scenarios of docs/itr2_scenarios.md that are not built yet. Remove each one here when it is.
NOT_BUILT = {
    "capital_gains": "Capital gains or losses, including share buyback",
    "virtual_digital_assets": "Crypto and other virtual digital assets",
    "losses_brought_forward": "Losses brought forward from earlier years",
    "winnings": "Lottery, betting or online game winnings",
    "gifts_or_property_below_value": "Taxable gifts, or property received below its value",
    "unexplained_income": "Unexplained income (s.68 to 69D)",
    "other_special_income": "Machinery rent, race horses, enhanced compensation interest, taxable insurance payout, early provident fund withdrawal, patent, carbon credit or GDR income",
    "income_of_others": "Income of a spouse, minor child or another person added to the taxpayer's",
    "pass_through_income": "Income from a business trust, investment fund or securitisation trust",
    "portuguese_civil_code": "Income shared with a spouse under s.5A",
    "hindu_undivided_family": "Return of a Hindu undivided family",
    "royalty_deduction_or_amt_credit": "Deduction u/s 80QQB or 80RRB, or minimum tax credit",
    "not_ordinarily_resident": "Non-resident, or resident but not ordinarily resident",
    "foreign_income": "Foreign income or relief for foreign tax",
    "foreign_retirement_account": "Foreign retirement account (s.89A)",
    "startup_share_tax_deferred": "Tax on start-up employee shares, put off to a later year",
    "tds_from_other_year_or_person": "TDS brought forward, carried forward or belonging to another person",
}


class Itr2Taxpayer(CommonFacts):
    """An individual, resident and ordinarily resident in India, whose return is ITR-2. More than two houses: only two can be
    self_occupied; enter the others as let_out with the rent they could fetch as annual_rent."""
    has_business_income: bool = False
    items_not_covered: list[Literal[*NOT_BUILT]] = Field(default_factory=list, description="Ask about each one and list all that apply. The engine cannot compute them yet and will refuse.")
