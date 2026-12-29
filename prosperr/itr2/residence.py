"""Residential status of an individual or a Hindu undivided family (s.6), and what follows from it."""
from typing import Literal, NamedTuple

from pydantic import Field, model_validator

from ..common import RULES
from ..models import Base, IncomeYear, Rupees
from ..years import FIRST, official_name
from .source_models import ANYONE, RESIDENT_ONLY

DAYS_THIS_YEAR = 365  # in both years; 366 from 1 Apr 2027


class Stay(Base):
    """Days in India. Count the day of arrival and the day of departure. For a citizen in the crew of a ship on an international
    voyage, leave out the days between joining and signing off in the Continuous Discharge Certificate (Rule 126). For a Hindu
    undivided family, the days and years are those of its manager."""
    income_year: IncomeYear = Field(FIRST, description="The year for which the status is needed: 2025-26 is Apr 2025 to Mar 2026.")
    status: Literal["individual", "huf"] = "individual"
    days_this_year: int = Field(ge=0, le=DAYS_THIS_YEAR, description="Days in India in the income year, 1 Apr to 31 Mar.")
    days_in_last_4_years: int = Field(ge=0, le=1461, description="Total of the 4 income years before it.")
    days_in_last_7_years: int = Field(ge=0, le=2557, description="Total of the 7 income years before it.")
    non_resident_years_in_last_10: int = Field(ge=0, le=10, description="In how many of the ten years before the income year the person was a non-resident.")
    nationality: Literal["citizen", "indian_origin", "other"] = Field(description="indian_origin: not a citizen, but the person, a parent or a grandparent was born in undivided India.")
    left_for_work_abroad: bool = Field(False, description="Citizen who left India during the year for a job abroad, or as crew of an Indian ship.")
    lives_abroad_and_visited: bool = Field(False, description="Lives outside India and only came on visits during the year.")
    income_except_foreign: Rupees = Field(0, description="Total income for the year without income from foreign sources, that is, income arising abroad unless it is from a business controlled in India.")
    taxed_in_another_country: bool = Field(True, description="Liable to tax in some other country because of living there or a similar link.")
    managed_wholly_abroad: bool = Field(False, description="Hindu undivided family only: its control and management was entirely outside India all year.")

    @model_validator(mode="after")
    def _check(self):
        if self.days_in_last_4_years > self.days_in_last_7_years:
            raise ValueError("days_in_last_7_years includes the last 4 years, so it cannot be less")
        if self.left_for_work_abroad and self.nationality != "citizen":
            raise ValueError("left_for_work_abroad matters only for a citizen of India")
        return self


class Status(NamedTuple):
    residence: str
    reason: str


def _days_needed(s: Stay) -> int:
    """s.6(1)(c) and Explanation 1: days this year that make a person resident if they were here 365 days in the last four years."""
    r = RULES["residence"]
    if s.left_for_work_abroad:
        return r["days_for_resident"]
    if s.lives_abroad_and_visited and s.nationality != "other":
        return r["days_for_visitor_with_high_income" if s.income_except_foreign > r["high_income"] else "days_for_resident"]
    return r["days_with_earlier_stay"]


def _status(s: Stay) -> Status:
    r = RULES["residence"]
    high_income = s.income_except_foreign > r["high_income"]
    if s.status == "huf":
        if s.managed_wholly_abroad:
            return Status("non_resident", "The family was managed wholly from outside India (s.6(2))")
    elif s.days_this_year < r["days_for_resident"]:
        needed = _days_needed(s)
        if s.days_this_year < needed or s.days_in_last_4_years < r["earlier_stay_days"]:
            if s.nationality == "citizen" and high_income and not s.taxed_in_another_country:
                return Status("not_ordinarily_resident", "A citizen with income above Rs 15 lakh here who is not liable to tax in any other "
                                                         "country is deemed resident, but not ordinarily resident (s.6(1A), 6(6)(d))")
            return Status("non_resident", f"In India for fewer than {r['days_for_resident']} days, and not for {needed} days or more with "
                                          f"{r['earlier_stay_days']} days in the last four years (s.6(1))")
        if needed == r["days_for_visitor_with_high_income"]:
            return Status("not_ordinarily_resident", "A visiting citizen or person of Indian origin with income above Rs 15 lakh here, in "
                                                     "India for 120 to 181 days (s.6(1) Explanation 1(b), 6(6)(c))")
    if s.non_resident_years_in_last_10 >= r["non_resident_years"]:
        return Status("not_ordinarily_resident", "Non-resident in at least nine of the last ten years (s.6(6))")
    if s.days_in_last_7_years <= r["days_in_seven_years"]:
        return Status("not_ordinarily_resident", "In India for 729 days or less in the last seven years (s.6(6))")
    return Status("resident", "Resident and ordinarily resident (s.6(1), (2) and (6))")


WHAT_IS_TAXED = {  # s.5, s.9
    "resident": "Income from anywhere in the world",
    "not_ordinarily_resident": "Income received or arising in India, and income abroad from a business controlled in or a profession set up in India",
    "non_resident": "Only income received or arising in India",
}


INCOME_115A = ("dividend_115A", "dividend_ifsc", "interest_foreign_currency", "interest_infrastructure_fund", "interest_194LC",
               "interest_194LC_4", "interest_194LC_9", "interest_194LD", "interest_business_trust", "dividend_business_trust",
               "units_foreign_currency", "royalty_or_technical_fees")
CHAPTER_XIIA = ("nri_investment_income", "long_term_115E")


def no_return_needed(residence: str, taxed: dict, gross_total_income: int, tds: int) -> bool:
    """s.115A(5) and 115G: a non-resident whose whole income is of these kinds, with tax deducted at the full rates."""
    if residence != "non_resident" or not taxed or gross_total_income > sum(line["income"] for line in taxed.values()):
        return False
    under_115a = all(name in INCOME_115A for name in taxed)
    under_115g = all(name.startswith("long_term") or name in CHAPTER_XIIA for name in taxed) and any(name in CHAPTER_XIIA for name in taxed)
    return (under_115a or under_115g) and tds >= sum(line["tax"] for line in taxed.values())


def wrong_for_residence(t) -> list[str]:
    """Income and sales under a section that is not open to someone of this residence. One of the two facts is wrong, so nothing is computed."""
    shared = [x for x in (*t.income_of_others, *t.pass_through, t.spouse_income_5a) if x]
    entries = [(x.kind, x.kind in RESIDENT_ONLY) for source in (t.other_sources, *shared) for x in source.flat_rate_income if x.kind not in ANYONE]
    entries += [(f"Sale {i} under section {s.special_section}", s.special_section == "115ACA") for i, s in enumerate(t.sales, 1) if s.special_section]
    return [f"{what}: only for {'residents' if for_residents else 'non-residents'}, but `residence` is {t.residence}. Correct one of them"
            for what, for_residents in dict.fromkeys(entries) if for_residents != t.is_resident]


def residential_status(stay: Stay) -> dict:
    status = _status(stay)
    return {**official_name(), "residence": status.residence, "reason": status.reason,
            "taxed_in_india": WHAT_IS_TAXED[status.residence]}
