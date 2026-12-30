"""Depreciation u/s 32 with Rule 5, gains on depreciable assets u/s 50, and capital spent on a specified business u/s 35AD."""
from datetime import date
from fractions import Fraction
from typing import NamedTuple

from ..basis import rupees
from ..common import RULES
from .asset_models import AssetBlock, AssetSold, PowerAsset


class BlockResult(NamedTuple):
    depreciation: int
    additional: int  # part of it u/s 32(1)(iia)
    gain: int  # short-term, at slab rates; negative for a loss
    sold_on: date | None
    closing_value: int
    capital_35ad: int  # deducted at once, and so not in the block
    depreciation_without_35ad: int  # what those assets would have had: s.115JC(2)(iii)


def _percent(amount, percent) -> int:
    return rupees(Fraction(amount) * Fraction(str(percent)) / 100)


def _price_for_gain(s: AssetSold) -> int:
    """s.50C: the stamp value of a building, if it is more than 110% of the price."""
    tolerance = RULES["capital_gains"]["stamp_value_tolerance_percent"]
    return s.stamp_value if s.stamp_value * 100 > s.amount * tolerance else s.amount


def block_result(b: AssetBlock, regime: str) -> BlockResult:
    r, old = RULES["depreciation"], regime == "old"
    rate = b.rate_percent if old else min(b.rate_percent, r["new_regime_highest_percent"])
    at_once = [a for a in b.bought if a.for_specified_business and old]
    bought = [a for a in b.bought if not (a.for_specified_business and old)]
    used = [a for a in bought if a.put_to_use_on]
    full = b.opening_value + sum(a.allowed_cost for a in used if a.full_rate)
    half = sum(a.allowed_cost for a in used if not a.full_rate)
    waiting = sum(a.allowed_cost for a in bought if not a.put_to_use_on)
    cost = full + half + waiting

    gain = sum(_price_for_gain(s) - s.selling_expenses for s in b.sold) - cost  # s.50(1) and (2)
    capital = sum(a.allowed_cost for a in at_once if a.put_to_use_on)
    without_35ad = sum(_percent(a.allowed_cost, rate if a.full_rate else Fraction(rate, 2)) for a in at_once if a.put_to_use_on)
    sold_on = max((s.sold_on for s in b.sold if s.sold_on), default=None)
    if b.sold and (gain > 0 or b.nothing_left):
        return BlockResult(0, 0, gain, sold_on, 0, capital, without_35ad)

    left = sum(s.amount for s in b.sold)  # taken off the assets with the full rate first: ITR-3 Schedule DPM
    parts = []
    for part in (full, half, waiting):
        taken = min(part, left)
        parts.append(part - taken)
        left -= taken
    full, half, waiting = parts
    normal = _percent(full, rate) + _percent(half, Fraction(rate, 2))
    additional = 0
    if old:  # s.115BAC(2) keeps it out of the new regime
        percent = r["additional_percent"]
        new = [a for a in used if a.new_plant_of_manufacturer]
        additional = sum(_percent(a.allowed_cost, percent if a.full_rate else Fraction(percent, 2)) for a in new) + _percent(b.new_plant_of_last_year, Fraction(percent, 2))
        additional = max(0, min(additional, full + half - normal))
    share = Fraction(b.business_use_percent, 100)
    normal, additional = rupees(normal * share), rupees(additional * share)
    return BlockResult(normal + additional, additional, 0, None, full + half + waiting - normal - additional, capital, without_35ad)


class PowerResult(NamedTuple):
    depreciation: int  # with what was lost on a sale: s.32(1)(iii)
    income: int  # s.41(2)


def power_result(a: PowerAsset, warnings: list) -> PowerResult:
    left = a.cost - a.depreciation_so_far
    if a.sold_for is None:
        rate = Fraction(str(a.rate_percent)) / (2 if a.used_for_less_than_180_days else 1)
        return PowerResult(max(0, min(left, _percent(a.cost, rate))), 0)
    if a.first_used_this_year:
        warnings.append("Power asset sold in the year it was first used: s.32(1)(iii) does not allow the loss. Enter the sale in sales")
        return PowerResult(0, 0)
    if a.sold_for > a.cost:
        warnings.append("Power asset sold for more than its cost: only the depreciation taken back is business income (s.41(2)). Enter the sale in sales for the rest, with the cost as it is")
    return PowerResult(max(0, left - a.sold_for), max(0, min(a.sold_for, a.cost) - left))
