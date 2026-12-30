"""Exemptions for putting a gain into a new house, farm land or bonds: s.54, 54B, 54EC, 54F and 115F."""
import calendar
from datetime import date

from ..common import RULES
from .sale_models import Reinvestment, Sale



def add_months(d: date, months: int) -> date:
    y, m = divmod(d.year * 12 + d.month - 1 + months, 12)
    return date(y, m + 1, min(d.day, calendar.monthrange(y, m + 1)[1]))


INDUSTRIAL = {"54D": "acquired_by_law", "54G": "moved_from_city", "54GA": "moved_to_sez"}  # any gain, also on assets with depreciation


def _why_not_industrial(s: Sale, x: Reinvestment) -> str | None:
    """s.54D: bought in the three years after. s.54G and 54GA: from a year before to three years after."""
    if s.industrial_undertaking != INDUSTRIAL[x.section]:
        return "the sale is not marked in industrial_undertaking as one of this section"
    first = s.sold_on if x.section == "54D" else add_months(s.sold_on, -12)
    if x.bought_on and not first <= x.bought_on <= add_months(s.sold_on, 36):
        return "the new asset was not bought within the time allowed"
    return None


def _why_not(s: Sale, x: Reinvestment, gain: int, long_term: bool) -> str | None:
    """The first condition of the section that is not met."""
    if x.section in INDUSTRIAL:
        return _why_not_industrial(s, x)
    land = s.kind == "land_or_building"
    if x.section != "54B" and not long_term:
        return "the asset sold was not held long enough"
    if x.two_houses and x.section != "54":
        return "only section 54 allows two houses"
    if x.section == "115F" and s.special_section != "115E":
        return "it is only for a non-resident Indian's foreign exchange asset, sold under special_section 115E"
    if x.section == "54" and not (land and s.residential_house):
        return "the asset sold was not a residential house"
    if x.section == "54F" and s.residential_house:
        return "the asset sold was a house: use section 54"
    if x.section == "54F" and x.owned_more_than_one_house:
        return "more than one other house was owned on the date of sale"
    if x.section == "54B" and not (land and s.farm_land_used_two_years):
        return "the asset sold was not farm land in use for two years"
    if x.section == "54EC" and not land:
        return "only gains on land or buildings qualify"
    if x.two_houses and gain > RULES["capital_gains"]["two_houses_gain_limit"]:
        return "two houses are allowed only for a gain up to Rs 2 crore"
    if x.bought_on:
        first = add_months(s.sold_on, -12) if x.section in ("54", "54F") and not x.constructed else s.sold_on
        months = {"54EC": 6, "115F": 6, "54B": 24}.get(x.section, 36 if x.constructed else 24)
        if x.constructed and x.bought_on <= s.sold_on:
            return "the new house was built before the sale. Only a house that is bought may come first: one that is built must be finished in the three years after the sale"
        if not first <= x.bought_on <= add_months(s.sold_on, months):
            return "the new asset was not bought within the time allowed"
    return None


def exemption(s: Sale, gain: int, net_price: int, long_term: bool, bonds_left: int, warnings: list) -> tuple[dict, int]:
    """({section: exempt amount}, amount put in 54EC bonds). `bonds_left` is what remains of the Rs 50 lakh limit on bonds."""
    out, bonds, house_left = {}, 0, RULES["capital_gains"]["new_house_cost_cap"]  # one limit for all that is spent and deposited
    for x in s.reinvestments:
        reason = _why_not(s, x, gain, long_term)
        if reason:
            warnings.append(f"Exemption u/s {x.section} not allowed: {reason}")
            continue
        money = x.spent + x.deposited
        if x.section in ("54", "54F"):
            money = min(money, house_left)
            house_left -= money
        if x.section == "54EC":
            money = min(money, bonds_left - bonds)
            bonds += money
        if x.section in ("54F", "115F"):  # in proportion to the net price put into the new asset
            exempt = gain if money >= net_price else (gain * money * 2 + net_price) // (2 * net_price)
        else:
            exempt = money
        out[x.section] = out.get(x.section, 0) + min(exempt, gain - sum(out.values()))
    return out, bonds
