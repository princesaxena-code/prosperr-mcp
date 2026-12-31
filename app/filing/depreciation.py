"""Schedules DPM, DOA and DEP of ITR-3: depreciation by block. The Act has one block for all assets of a kind with one rate, so the same block of two businesses is put together."""
from fractions import Fraction
from typing import NamedTuple

from prosperr.business.asset_models import AssetBlock
from prosperr.business.depreciation import block_result
from prosperr.common import RULES, nearest
from prosperr.itr3.models import Itr3Taxpayer

from .needs import Needs

PLACES = {("plant", rate): ("ScheduleDPM", ("PlantMachinery", f"Rate{rate}")) for rate in (15, 30, 40, 45)} | {("building", rate): ("ScheduleDOA", ("Building", f"Rate{rate}")) for rate in (5, 10, 40)} | {
    ("furniture", 10): ("ScheduleDOA", ("FurnitureFittings", "Rate10")), ("intangible", 25): ("ScheduleDOA", ("IntangibleAssets", "Rate25")), ("ship", 20): ("ScheduleDOA", ("Ships", "Rate20"))}


class Block(NamedTuple):
    opening: int = 0
    full: int = 0  # additions used for 180 days or more
    half: int = 0
    sold: int = 0
    new_full: int = 0  # additional depreciation on new plant, by when it was put to use
    new_half: int = 0
    last_year: int = 0
    total: int = 0
    private: int = 0  # not allowed u/s 38(2)

    def plus(self, other: "Block") -> "Block":
        return Block(*(a + b for a, b in zip(self, other)))


def schedules(n: Needs, t: Itr3Taxpayer, regime: str) -> tuple[dict, int]:
    """(the schedules, depreciation allowed in all)"""
    found: dict[tuple, Block] = {}
    for b in t.businesses:
        for x in b.asset_blocks:
            if b.kind == "speculation":
                n.cannot.append("Assets of a speculation business: the format gives all depreciation to the other businesses")
            most = RULES["depreciation"]["new_regime_highest_percent"]
            key = (x.kind, min(x.rate_percent, most) if regime == "new" else x.rate_percent)
            found[key] = found.get(key, Block()).plus(_block(n, x, key[1], regime))
    out: dict[str, dict] = {}
    for key, b in found.items():
        name, (part, rate) = PLACES[key]
        out.setdefault(name, {}).setdefault(part, {})[rate] = {"DepreciationDetail": _lines(n, b, key)}
    allowed = {key: b.total - b.private for key, b in found.items()}
    return {**out, "ScheduleDEP": _summary(allowed) if found else None}, sum(allowed.values())


def _percent(amount: int, percent) -> int:
    return nearest(Fraction(amount) * Fraction(percent) / 100)


def _block(n: Needs, x: AssetBlock, rate: int, regime: str) -> Block:
    worked = block_result(x, regime)
    if worked.gain or x.sold and x.nothing_left:
        n.cannot.append("A gain or loss on assets on which depreciation was claimed (s.50, Schedule DCG)")
    if any(a.put_to_use_on is None for a in x.bought):
        n.cannot.append("Assets bought but not yet put to use: the depreciation schedules have no line for them")
    if rate == 45 and x.bought:
        n.cannot.append("Assets bought in the 45% block: it takes only those bought up to March 2020")
    used = [a for a in x.bought if a.put_to_use_on]
    full, half = (sum(a.allowed_cost for a in used if a.full_rate is wanted) for wanted in (True, False))
    sold = sum(s.amount for s in x.sold)
    normal = _normal(x.opening_value, full, half, sold, rate)
    extra = (0, 0, 0)
    if regime == "old":
        percent = RULES["depreciation"]["additional_percent"]
        new = [a for a in used if a.new_plant_of_manufacturer]
        extra = (sum(_percent(a.allowed_cost, percent) for a in new if a.full_rate), sum(_percent(a.allowed_cost, Fraction(percent, 2)) for a in new if not a.full_rate), _percent(x.new_plant_of_last_year, Fraction(percent, 2)))
    total = sum(normal) + sum(extra)
    if x.business_use_percent == 100 and total != worked.depreciation and not worked.gain:
        n.cannot.append("Additional depreciation that is more than what is left of the block")
    return Block(x.opening_value, full, half, sold, *extra, total, total - worked.depreciation)


def _on(opening: int, full: int, half: int, sold: int) -> tuple[int, int]:
    """What bears the full and the half rate, once the price of what was sold is off. It comes off the first part first."""
    return max(0, opening + full - sold), max(0, half - max(0, sold - opening - full))


def _normal(opening: int, full: int, half: int, sold: int, rate: int) -> tuple[int, int]:
    at_full, at_half = _on(opening, full, half, sold)
    return _percent(at_full, rate), _percent(at_half, Fraction(rate, 2))


def _lines(n: Needs, b: Block, key: tuple) -> dict:
    kind, rate = key
    at_full, at_half = _on(b.opening, b.full, b.half, b.sold)
    normal = _normal(b.opening, b.full, b.half, b.sold, rate)
    if abs(sum(normal) + b.new_full + b.new_half + b.last_year - b.total) > 2:
        n.cannot.append("Two businesses with assets of the same block, where one sold more than it had: the format has one line for both")
    total = b.total
    normal = (total - normal[1] - b.new_full - b.new_half - b.last_year, normal[1])
    if b.private:
        n.notes.append("Assets partly for private use: this file takes their whole depreciation off the closing value, as the portal does. By the Act only the business part comes off, so carry the engine's closing value to next year")
    out = {"WDVFirstDay": b.opening, "RealizationTotalPeriod": b.sold - (b.half - at_half), "FullRateDeprAmt": at_full, "DepreciationAtFullRate": normal[0], "TotalDepreciation": total, "DepDisAllowUs38_2": b.private,
           "NetAggregateDepreciation": total - b.private, "ProportionateAggDepreciation": 0, "ExpdrOnTrforSaleAsset": 0, "CapGainUs50": 0, "WDVLastDay": max(0, at_full + at_half - total)}
    if kind == "plant":
        out["Total"] = b.opening
    if rate != 45:
        out |= {"AdditionsGrThan180Days": b.full, "AdditionsLessThan180Days": b.half, "RealizationPeriodLessThan180days": b.half - at_half, "HalfRateDeprAmt": at_half, "DepreciationAtHalfRate": normal[1]}
        if kind == "plant":
            out |= {"AddlnDeprOnGT180DayAdditions": b.new_full, "AddlnDeprOnLessThan180DayAdditions": b.new_half, "AddlnDeprOnAssetLessThan180Days": b.last_year}
    return out


def _summary(allowed: dict[tuple, int]) -> dict:
    def of(kind: str, rates: tuple) -> dict[str, int]:
        return {f"DeprBlockTot{rate}Percent": allowed.get((kind, rate), 0) for rate in rates}
    plant, building = of("plant", (15, 30, 40, 45)), of("building", (5, 10, 40))
    return {"SummaryFromDeprSch": {"PlantMachinerySummary": {**plant, "TotPlntMach": sum(plant.values())}, "BuildingSummary": {**building, "TotBuildng": sum(building.values())}, "FurnitureSummary": allowed.get(("furniture", 10), 0),
                                   "IntangibleAssetSummary": allowed.get(("intangible", 25), 0), "ShipsSummary": allowed.get(("ship", 20), 0), "TotalDepreciation": sum(allowed.values())}}
