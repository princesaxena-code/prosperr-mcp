"""What business income adds to the loss schedules in ITR-3: rows and a column of Schedules CYLA and BFLA, Schedule CFL with its other names, and Schedule UD."""
from typing import NamedTuple

from prosperr.itr2.losses import in_time
from prosperr.itr3.models import Itr3Taxpayer

from .needs import Needs
from .portal import Portal

GROUP = "Losses of earlier years"
ROWS = {"salary": "Salary", "business": "BusProfExclSpecProf", "speculation": "SpeculativeInc", "specified": "SpecifiedInc"}  # {the engine's pool: its row}
FIELDS = {"house_property": "TotalHPPTILossCF", "business": "BusLossOthThanSpecLossCF", "speculation": "LossFrmSpecBusCF", "short_term": "TotalSTCGPTILossCF", "long_term": "TotalLTCGPTILossCF", "race_horses": "OthSrcLossRaceHorseCF"}
FIRST_WITH_ALL_KINDS = 2022  # losses of speculation and race horses last four years, so older years have no field for them


class Head(NamedTuple):
    """The head after its own set-off (Table E of Schedule BP)."""
    ordinary: int  # negative for a loss
    speculation: int
    in_head: int  # loss of the ordinary business set against speculation profit

    @property
    def income(self) -> dict[str, int]:
        return {"BusProfExclSpecProf": max(0, self.ordinary), "SpeculativeInc": max(0, self.speculation) - self.in_head, "SpecifiedInc": 0}

    @property
    def loss(self) -> int:
        return max(0, -self.ordinary) - self.in_head


def _name(first_year: int) -> str:
    return {2018: "LossCFFromPrevYrToAY", 2019: "LossCFCurrentAssmntYear"}.get(first_year, f"LossCFCurrentAssmntYear{first_year + 1}")


def _summary(amounts: dict[str, int]) -> dict:
    return {"LossSummaryDetail": {**{field: amounts.get(kind, 0) for kind, field in FIELDS.items()}, "LossFrmSpecifiedBusCF": 0}}


def carried(n: Needs, p: Portal, t: Itr3Taxpayer, r: dict, regime: str) -> tuple[dict | None, int]:
    """(Schedule CFL, losses of this year for later ones)"""
    out, before = {}, dict.fromkeys(FIELDS, 0)
    for x in t.losses_brought_forward:
        usable = {k: getattr(x, k) if in_time(x, k) and (k == "house_property" or x.return_filed_on_time) else 0 for k in FIELDS}
        barred = min(usable["business"], x.business_from_deductions_barred_in_new_regime) if regime == "new" else 0
        gross = usable["business"]
        usable["business"] -= barred
        usable["house_property"] -= min(usable["house_property"], x.from_own_use_interest) if regime == "new" else 0
        if not any(usable.values()) and not gross:
            continue
        year = int(x.assessment_year[:4])
        name = _name(year)
        fields = {field: usable[k] for k, field in FIELDS.items() if year >= FIRST_WITH_ALL_KINDS or k not in ("speculation", "race_horses")}
        out[name] = {"CarryFwdLossDetail": {"DateOfFiling": n.ask(f"loss.{x.assessment_year}", f"Return of {x.assessment_year}: date it was filed", f"ScheduleCFL.{name}.CarryFwdLossDetail.DateOfFiling", p.filed_on(x.assessment_year), group=GROUP),
                                            **fields, "BrtFwdBusLoss": gross, "AdjustAccTax115BACAmt": barred}}
        before = {k: before[k] + usable[k] for k in FIELDS}
    now = {k: r["losses_carried_forward"].get(k, 0) for k in FIELDS}
    if not out and not any(now.values()):
        return None, 0
    off = {k: r["losses_set_off"].get(f"earlier_{k}_loss", 0) for k in FIELDS}
    later = {k: now[k] + sum(r["earlier_losses_carried_forward"].get(k, {}).values()) for k in FIELDS}
    for name, amounts in (("TotalOfBFLossesEarlierYrs", before), ("AdjTotBFLossInBFLA", off), ("CurrentAYloss", now), ("TotalLossCFSummary", later)):
        out[name] = _summary(amounts)
    return out, sum(now.values())


def unused_depreciation(t: Itr3Taxpayer, r: dict, regime: str) -> dict | None:
    """Schedule UD. The oldest year is used first, as in the engine."""
    left, rows = r["earlier_losses_carried_forward"].get("depreciation", {}), []
    for x in sorted(t.depreciation_brought_forward, key=lambda x: x.assessment_year):
        barred = x.from_deductions_barred_in_new_regime if regime == "new" else 0
        rest = left.get(x.assessment_year, 0)
        rows.append({"AssYr": x.assessment_year, "AmtBFUD": x.amount, "AdjustAccTax115BACAmt": barred, "AmtDeprSOCY": x.amount - barred - rest, "BalCFNY": rest, "AmtBFUAllow": 0, "AmtAllowSOCY": 0, "AllowBalCFNY": 0})
    if not rows:
        return None

    def total(field: str) -> int:
        return sum(x[field] for x in rows)
    return {"CurrAssYr": "2026-27", "CurBalCFNY": 0, "CurAllowBalCFNY": 0, "ScheduleUD": rows, "TotBFUDepritAmt": total("AmtBFUD"), "TotAdjustAccTax115BACAmt": total("AdjustAccTax115BACAmt"), "TotCurYrdepritSetoffInc": total("AmtDeprSOCY"),
            "TotDepritBalCFNY": total("BalCFNY"), "TotBFUAllowAmt": 0, "TotCurYrAllowSetoffInc": 0, "TotalBalCFNY": 0}
