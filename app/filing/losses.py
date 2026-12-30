"""How losses were set off: Table E of Schedule CG, and Schedules CYLA, BFLA and CFL. All of it follows the engine's own order; if the format cannot show that order, the file is refused."""
from typing import NamedTuple

from prosperr.common import RULES, year_number
from prosperr.itr2.losses import in_time
from prosperr.itr2.models import Itr2Taxpayer

from .gains import Gains
from .needs import Needs, put
from .portal import Portal
from .sources import spread

GROUP = "Losses of earlier years"
POOLS = {"20": ("short_term_111A",), "slab": ("short_term_slab",), "12.5": ("long_term_112", "long_term_112A")}
ROWS = {"20": ("InStcg20Per", "STCG20Per", "ShortTermUnder20Per"), "slab": ("InStcgAppRate", "STCGAppRate", "ShortTermUnderAppRate"), "12.5": ("InLtcg12_5Per", "LTCG12_5Per", "LongTermUnder12_5Per")}
COLUMNS = {"20": "StclSetoff20Per", "slab": "StclSetoffAppRate", "12.5": "LtclSetOff12_5Per"}
NTH = {8: "Prev8thYearFromAY", 7: "Prev7thYearFromAY", 6: "Prev6thYearFromAY", 5: "Prev5thYearFromAY", 4: "Prev4thYearFromAY", 3: "Prev3rdYearFromAY", 2: "Prev2ndYearFromAY", 1: "PrevYrToAY"}


class SetOff(NamedTuple):
    schedules: dict
    table_e: dict
    table_f: dict
    after_gains: dict[str, int]  # gains by rate, once losses on other sales are off
    this_year: int  # losses of the year set off against other heads
    earlier: int
    carried: int  # losses of the year, for later ones


def _taken(against: dict, kinds: tuple[str, ...], pools: tuple[str, ...]) -> int:
    return sum(against.get(kind, {}).get(pool, 0) for kind in kinds for pool in pools)


def set_off(n: Needs, p: Portal, t: Itr2Taxpayer, r: dict, g: Gains, regime: str) -> SetOff:
    against = r["losses_set_off_against"]
    table_e, after = _table_e(n, against, g)
    cyla, left, this_year = _cyla(n, r, against, after, regime)
    bfla, final, earlier = _bfla(n, against, left, r)
    cfl, carried = _cfl(n, p, t, r, regime)
    f = n.form.empty("ScheduleCGFor23.AccruOrRecOfCG")
    for bucket, (_, _, name) in ROWS.items():
        arisen = [sum(x) for x in zip(*(g.periods.get(pool, (0,) * 5) for pool in POOLS[bucket]))]
        f[name] = spread(final[bucket], tuple(arisen))
    return SetOff({"ScheduleCYLA": cyla, "ScheduleBFLA": bfla, "ScheduleCFL": cfl}, table_e, f, after, this_year, earlier, carried)


def _table_e(n: Needs, against: dict, g: Gains) -> tuple[dict, dict[str, int]]:
    out = n.form.empty("ScheduleCGFor23.CurrYrLosses")
    income, loss = {k: max(0, v) for k, v in g.buckets.items()}, {k: max(0, -v) for k, v in g.buckets.items()}
    out["InLossSetOff"] |= {COLUMNS[k]: v for k, v in loss.items()}
    left, after = dict(loss), {}
    pools = {pool: max(0, sum(parts)) for pool, parts in g.periods.items()}
    for bucket, (row, _, _) in ROWS.items():
        after[bucket] = sum(pools.get(pool, 0) for pool in POOLS[bucket]) - _taken(against, ("short_term_loss", "long_term_loss"), POOLS[bucket])
        use, line = income[bucket] - after[bucket], {"CurrYearIncome": income[bucket], "CurrYrCapGain": after[bucket]}
        for source in ("20", "slab"):
            if source != bucket and use > 0:
                used = min(use, left[source])
                left[source] -= used
                use -= used
                line[COLUMNS[source]] = used
        if use:
            n.cannot.append("Losses on sales set off in an order that the format's Table E cannot show")
        out[row] = {**out[row], **line}
    out["TotLossSetOff"] |= {COLUMNS[k]: loss[k] - left[k] for k in loss}
    out["LossRemainSetOff"] |= {COLUMNS[k]: v for k, v in left.items()}
    return out, after


def _cyla(n: Needs, r: dict, against: dict, gains: dict[str, int], regime: str) -> tuple[dict, dict[str, int], int]:
    house, other = r["income_from_house_property"], r["other_sources"]["income_from_other_sources"]
    income = {"Salary": r["salary"]["income_from_salary"], "HP": max(0, house), "OthSrcExclRaceHorse": max(0, other), "OthSrcRaceHorse": max(0, r["race_horses"])}
    by_house, by_other = (against.get(k, {}) for k in ("house_property_loss", "other_sources_loss"))
    # Income at slab rates is one pool for the engine. The portal wants an other-source loss to go against race horses first (rule 267).
    taken: dict[str, dict[str, int]] = {}
    for column, loss, order in (("OthSrcLossNoRaceHorseSetoff", by_other, ("OthSrcRaceHorse", "Salary", "HP")), ("HPlossCurYrSetoff", by_house, ("Salary", "OthSrcExclRaceHorse", "OthSrcRaceHorse"))):
        rest = loss.get("other_heads", 0)
        for row in order:
            used = min(rest, income[row] - sum(taken.get(row, {}).values()))
            rest -= used
            taken.setdefault(row, {})[column] = used
        for bucket, (_, row, _) in ROWS.items():
            taken.setdefault(row, {})[column] = sum(loss.get(pool, 0) for pool in POOLS[bucket])
    if any(pool not in ("other_heads", *(x for y in POOLS.values() for x in y)) for loss in (by_house, by_other) for pool in loss):
        n.cannot.append("A loss set off against winnings: the format has no place for it")
    income |= {row: gains[bucket] for bucket, (_, row, _) in ROWS.items()}
    out, left = n.form.empty("ScheduleCYLA"), {}
    for row, amount in income.items():
        left[row] = amount - sum(taken.get(row, {}).values())
        out[row] = {"IncCYLA": {"IncOfCurYrUnderThatHead": amount, **taken.get(row, {}), "IncOfCurYrAfterSetOff": left[row]}}
    out["OthSrcExclRaceHorse"]["IncCYLA"].pop("OthSrcLossNoRaceHorseSetoff", None)
    out["HP"]["IncCYLA"].pop("HPlossCurYrSetoff", None)
    off = sum(by_house.values()), sum(by_other.values())
    # In the new regime a house loss is shown, but neither set off nor left over (rules 250, 264 and 265).
    out |= {"TotalCurYr": {"TotHPlossCurYr": max(0, -house), "TotOthSrcLossNoRaceHorse": max(0, -other)}, "TotalLossSetOff": {"TotHPlossCurYrSetoff": off[0], "TotOthSrcLossNoRaceHorseSetoff": off[1]},
            "LossRemAftSetOff": {"BalHPlossCurYrAftSetoff": 0 if regime == "new" else max(0, -house) - off[0], "BalOthSrcLossNoRaceHorseAftSetoff": max(0, -other) - off[1]}}
    return out, left, sum(off)


def _bfla(n: Needs, against: dict, income: dict[str, int], r: dict) -> tuple[dict, dict[str, int], int]:
    out, total, final = n.form.empty("ScheduleBFLA"), 0, {}
    used = {"HP": sum(against.get("earlier_house_property_loss", {}).values()), "OthSrcRaceHorse": sum(against.get("earlier_race_horses_loss", {}).values())}
    used |= {row: _taken(against, ("earlier_short_term_loss", "earlier_long_term_loss"), POOLS[bucket]) for bucket, (_, row, _) in ROWS.items()}
    for row, amount in income.items():
        off = used.get(row, 0)
        total += off
        final[row] = amount - off
        if final[row] < 0:
            n.cannot.append("Losses of earlier years set off in an order that Schedule BFLA cannot show")
        out[row] = {"IncBFLA": {"IncOfCurYrUndHeadFromCYLA": amount, **({"BFlossPrevYrUndSameHeadSetoff": off} if row not in ("Salary", "OthSrcExclRaceHorse") else {}), "IncOfCurYrAfterSetOffBFLosses": final[row]}}
    out |= {"TotalBFLossSetOff": {"TotBFLossSetoff": total}, "IncomeOfCurrYrAftCYLABFLA": sum(final.values())}
    return out, {bucket: final[row] for bucket, (_, row, _) in ROWS.items()}, total


def _summary(house: int, short: int, long: int, horses: int) -> dict:
    return {"LossSummaryDetail": {"TotalHPPTILossCF": house, "TotalSTCGPTILossCF": short, "TotalLTCGPTILossCF": long, "OthSrcLossRaceHorseCF": horses}}


KINDS = ("house_property", "short_term", "long_term", "race_horses")


def _cfl(n: Needs, p: Portal, t: Itr2Taxpayer, r: dict, regime: str) -> tuple[dict | None, int]:
    out, before = {}, dict.fromkeys(KINDS, 0)
    for x in t.losses_brought_forward:
        usable = {k: getattr(x, k) if in_time(x, k) and (k == "house_property" or x.return_filed_on_time) else 0 for k in KINDS}
        usable["house_property"] -= min(usable["house_property"], x.from_own_use_interest) if regime == "new" else 0
        if not any(usable.values()):
            continue
        age = year_number() - int(x.assessment_year[:4])
        name = f"LossCFFrom{NTH[age]}"
        row = {"DateOfFiling": n.ask(f"loss.{x.assessment_year}", f"Return of {x.assessment_year}: date it was filed", f"ScheduleCFL.{name}.CarryFwdLossDetail.DateOfFiling", p.filed_on(x.assessment_year), group=GROUP),
               "TotalSTCGPTILossCF": usable["short_term"], "TotalLTCGPTILossCF": usable["long_term"], "TotalHPPTILossCF": usable["house_property"]}
        if age <= RULES["losses"]["years_forward"]["race_horses"]:
            row["OthSrcLossRaceHorseCF"] = usable["race_horses"]
        out[name] = {"CarryFwdLossDetail": row}
        before = {k: before[k] + usable[k] for k in KINDS}
    now = {k: r["losses_carried_forward"].get(k, 0) for k in KINDS}
    if not any(before.values()) and not any(now.values()):
        return None, 0
    off = {k: r["losses_set_off"].get(f"earlier_{k}_loss", 0) for k in KINDS}
    later = {k: now[k] + sum(r["earlier_losses_carried_forward"].get(k, {}).values()) for k in KINDS}
    for name, amounts in (("TotalOfBFLossesEarlierYrs", before), ("AdjTotBFLossInBFLA", off), ("CurrentAYloss", now), ("TotalLossCFSummary", later)):
        out[name] = _summary(*(amounts[k] for k in KINDS))
    return out, sum(now.values())


def with_tables(schedules: dict, s: SetOff, crypto: dict) -> dict:
    """Schedule CG with the tables on losses and dates, and its totals."""
    if not schedules["ScheduleCGFor23"]:
        return schedules
    gains, coins = sum(s.after_gains.values()), sum(crypto["DateRange"].values())
    return {**schedules, "ScheduleCGFor23": put(schedules["ScheduleCGFor23"], {"SumOfCGIncm": gains, "IncmFromVDATrnsf": coins, "TotScheduleCGFor23": gains + coins, "CurrYrLosses": s.table_e, "AccruOrRecOfCG": {**s.table_f, "VDATrnsfGainsUnder30Per": crypto}})}
