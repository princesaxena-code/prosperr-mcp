"""Exemptions for putting a gain into a new house, farm land or bonds: s.54, 54B, 54EC, 54F and 115F."""
import calendar
from datetime import date

from ..common import RULES
from .sale_models import Reinvestment, Sale

R = RULES["capital_gains"]


def add_months(d: date, months: int) -> date:
    y, m = divmod(d.year * 12 + d.month - 1 + months, 12)
    return date(y, m + 1, min(d.day, calendar.monthrange(y, m + 1)[1]))


def _why_not(s: Sale, x: Reinvestment, gain: int, long_term: bool) -> str | None:
    """The first condition of the section that is not met."""
    land = s.kind == "land_or_building"
    if x.section != "54B" and not long_term:
        return "the asset sold was not held long enough"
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
    if x.two_houses and gain > R["two_houses_gain_limit"]:
        return "two houses are allowed only for a gain up to Rs 2 crore"
    if x.bought_on:
        first = add_months(s.sold_on, -12) if x.section in ("54", "54F") and not x.constructed else s.sold_on
        months = {"54EC": 6, "115F": 6, "54B": 24}.get(x.section, 36 if x.constructed else 24)
        if not (x.constructed or first <= x.bought_on) or x.bought_on > add_months(s.sold_on, months):
            return "the new asset was not bought within the time allowed"
    return None


def exemption(s: Sale, gain: int, net_price: int, long_term: bool, bonds_left: int, warnings: list) -> tuple[dict, int]:
    """({section: exempt amount}, amount put in 54EC bonds). `bonds_left` is what remains of the Rs 50 lakh limit on bonds."""
    out, bonds = {}, 0
    for x in s.reinvestments:
        reason = _why_not(s, x, gain, long_term)
        if reason:
            warnings.append(f"Exemption u/s {x.section} not allowed: {reason}")
            continue
        money = x.spent + x.deposited
        if x.section in ("54", "54F"):
            money = min(money, R["new_house_cost_cap"])
        if x.section == "54EC":
            money = min(money, bonds_left - bonds)
            bonds += money
        if x.section in ("54F", "115F"):  # in proportion to the net price put into the new asset
            exempt = gain if money >= net_price else (gain * money * 2 + net_price) // (2 * net_price)
        else:
            exempt = money
        out[x.section] = out.get(x.section, 0) + min(exempt, gain - sum(out.values()))
    return out, bonds
