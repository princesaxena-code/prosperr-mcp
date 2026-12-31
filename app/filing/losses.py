"""How losses were set off: Table E of Schedule CG, and Schedules CYLA, BFLA and CFL. All of it follows the engine's own order; if the format cannot show that order, the file is refused."""
from typing import NamedTuple

from prosperr.common import RULES, year_number
from prosperr.itr2.losses import in_time
from prosperr.itr2.models import Itr2Taxpayer

from . import business_losses
from .business_losses import Head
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


def set_off(n: Needs, p: Portal, t: Itr2Taxpayer, r: dict, g: Gains, regime: str, head: Head | None = None) -> SetOff:
    """`head` is the business income of ITR-3, after its own set-off."""
    against = r["losses_set_off_against"]
    table_e, after = _table_e(n, against, g)
    cyla, left, this_year = _cyla(n, r, against, after, regime, head)
    bfla, final, earlier = _bfla(n, against, left, head)
    cfl, carried = (business_losses.carried if head else _cfl)(n, p, t, r, regime)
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


def _cyla(n: Needs, r: dict, against: dict, gains: dict[str, int], regime: str, head: Head | None) -> tuple[dict, dict[str, int], int]:
    house, other = r["income_from_house_property"], r["other_sources"]["income_from_other_sources"]
    income = {"Salary": r["salary"]["income_from_salary"], "HP": max(0, house), **(head.income if head else {}), "OthSrcExclRaceHorse": max(0, other), "OthSrcRaceHorse": max(0, r["race_horses"])}
    by_house, by_other, by_business = (against.get(k, {}) for k in ("house_property_loss", "other_sources_loss", "business_loss"))
    by_business = {pool: amount for pool, amount in by_business.items() if pool not in business_losses.ROWS}  # the rest is in Table E of Schedule BP
    # Income at slab rates is one pool for the engine. The portal wants an other-source loss to go against race horses first (rule 267).
    columns = [("OthSrcLossNoRaceHorseSetoff", by_other, ("OthSrcRaceHorse", "Salary", "HP")), ("HPlossCurYrSetoff", by_house, ("Salary", "OthSrcExclRaceHorse", "OthSrcRaceHorse"))]
    kept, own = {}, {}
    if head:  # salary and each kind of business are pools of their own, and what earlier house and race horse losses use has to be left for them
        columns = [(column, loss, tuple(row for row in order if row != "Salary")) for column, loss, order in columns] + [("BusLossSetoff", by_business, ("OthSrcExclRaceHorse", "HP", "OthSrcRaceHorse"))]
        own = business_losses.ROWS
        kept = {"HP": _taken(against, ("earlier_house_property_loss",), ("other_heads",)), "OthSrcRaceHorse": _taken(against, ("earlier_race_horses_loss",), ("other_heads",))}
    columns[0] = (columns[0][0], _horses_first(against, by_other, income, kept, ("HP", "OthSrcExclRaceHorse", "OthSrcRaceHorse") if head else ("Salary", "HP", "OthSrcExclRaceHorse", "OthSrcRaceHorse")), columns[0][2])
    taken: dict[str, dict[str, int]] = {}
    for column, loss, order in columns:
        rest = loss.get("other_heads", 0)
        for row in order:
            used = max(0, min(rest, income[row] - sum(taken.get(row, {}).values()) - kept.get(row, 0)))
            rest -= used
            taken.setdefault(row, {})[column] = used
        if rest:
            n.cannot.append("Losses of the year set off in an order that Schedule CYLA cannot show")
        for pool, row in own.items():
            taken.setdefault(row, {})[column] = loss.get(pool, 0)
        for bucket, (_, row, _) in ROWS.items():
            taken.setdefault(row, {})[column] = sum(loss.get(pool, 0) for pool in POOLS[bucket])
    if any(pool not in ("other_heads", *own, *(x for y in POOLS.values() for x in y)) for _, loss, _ in columns for pool in loss):
        n.cannot.append("A loss set off against winnings: the format has no place for it")
    income |= {row: gains[bucket] for bucket, (_, row, _) in ROWS.items()}
    out, left = n.form.empty("ScheduleCYLA"), {}
    for row, amount in income.items():
        left[row] = amount - sum(taken.get(row, {}).values())
        out[row] = {"IncCYLA": {"IncOfCurYrUnderThatHead": amount, **taken.get(row, {}), "IncOfCurYrAfterSetOff": left[row]}}
    if 0 < taken["OthSrcRaceHorse"]["OthSrcLossNoRaceHorseSetoff"] < min(income["OthSrcRaceHorse"], sum(by_other.values())) or by_other and income["OthSrcRaceHorse"] and not taken["OthSrcRaceHorse"]["OthSrcLossNoRaceHorseSetoff"]:
        n.cannot.append("Income from race horses that other losses use up, so that the loss from other sources cannot come first there (ITR-2 portal rule 267, ITR-3 rule 576)")
    no_place = [("OthSrcExclRaceHorse", "OthSrcLossNoRaceHorseSetoff"), ("HP", "HPlossCurYrSetoff")] + ([(row, "BusLossSetoff") for row in ("Salary", *head.income)] if head else [])
    for row, column in no_place:
        out[row]["IncCYLA"].pop(column, None)
    off = [sum(loss.values()) for loss in (by_house, by_other, by_business)]
    # In the new regime a house loss is shown, but neither set off nor left over (rules 250, 264 and 265).
    of_house = {"TotalCurYr": max(0, -house), "TotalLossSetOff": off[0], "LossRemAftSetOff": 0 if regime == "new" else max(0, -house) - off[0]}
    of_other = {"TotalCurYr": max(0, -other), "TotalLossSetOff": off[1], "LossRemAftSetOff": max(0, -other) - off[1]}
    of_business = {"TotalCurYr": head.loss, "TotalLossSetOff": off[2], "LossRemAftSetOff": head.loss - off[2]} if head else {}
    for part, house_name, other_name, business_name in (("TotalCurYr", "TotHPlossCurYr", "TotOthSrcLossNoRaceHorse", "TotBusLoss"), ("TotalLossSetOff", "TotHPlossCurYrSetoff", "TotOthSrcLossNoRaceHorseSetoff", "TotBusLossSetoff"),
                                                        ("LossRemAftSetOff", "BalHPlossCurYrAftSetoff", "BalOthSrcLossNoRaceHorseAftSetoff", "BalBusLossAftSetoff")):
        out[part] = {house_name: of_house[part], other_name: of_other[part], **({business_name: of_business[part]} if head else {})}
    return out, left, sum(off)


def _horses_first(against: dict, loss: dict[str, int], income: dict[str, int], kept: dict[str, int], pool_rows: tuple[str, ...]) -> dict[str, int]:
    """The engine may set an other-source loss against salary, profit or gains before race horses. All are taxed at slab rates, so the portal's order gives the same tax."""
    room = sum(income[row] for row in pool_rows) - sum(x.get("other_heads", 0) for x in against.values())
    wanted = min(room, income["OthSrcRaceHorse"] - kept.get("OthSrcRaceHorse", 0) - loss.get("other_heads", 0))
    out = dict(loss)
    for pool in ("short_term_slab", "business", "speculation", "salary"):
        move = max(0, min(wanted, out.get(pool, 0)))
        if move:
            out |= {pool: out[pool] - move, "other_heads": out.get("other_heads", 0) + move}
            wanted -= move
    return out


def _bfla(n: Needs, against: dict, income: dict[str, int], head: Head | None) -> tuple[dict, dict[str, int], int]:
    out, total, final, worn = n.form.empty("ScheduleBFLA"), 0, {}, {}
    used = {"HP": sum(against.get("earlier_house_property_loss", {}).values()), "OthSrcRaceHorse": sum(against.get("earlier_race_horses_loss", {}).values())}
    used |= {row: _taken(against, ("earlier_short_term_loss", "earlier_long_term_loss"), POOLS[bucket]) for bucket, (_, row, _) in ROWS.items()}
    if head:
        used |= {row: _taken(against, ("earlier_business_loss", "earlier_speculation_loss"), (pool,)) for pool, row in business_losses.ROWS.items() if pool != "salary"}
        worn = _old_depreciation(n, against.get("earlier_depreciation", {}), {row: amount - used.get(row, 0) for row, amount in income.items()})
    for row, amount in income.items():
        off, more = used.get(row, 0), worn.get(row, 0)
        total += off
        final[row] = amount - off - more
        if final[row] < 0:
            n.cannot.append("Losses of earlier years set off in an order that Schedule BFLA cannot show")
        out[row] = {"IncBFLA": {"IncOfCurYrUndHeadFromCYLA": amount, **({"BFlossPrevYrUndSameHeadSetoff": off} if row not in ("Salary", "OthSrcExclRaceHorse") else {}),
                                **({"BFUnabsorbedDeprSetoff": more, "BFAllUs35Cl4Setoff": 0} if head and row != "Salary" else {}), "IncOfCurYrAfterSetOffBFLosses": final[row]}}
    out |= {"TotalBFLossSetOff": {"TotBFLossSetoff": total, **({"TotUnabsorbedDeprSetoff": sum(worn.values()), "TotAllUs35cl4Setoff": 0} if head else {})}, "IncomeOfCurrYrAftCYLABFLA": sum(final.values())}
    return out, {bucket: final[row] for bucket, (_, row, _) in ROWS.items()}, total + sum(worn.values())


def _old_depreciation(n: Needs, used: dict[str, int], room: dict[str, int]) -> dict[str, int]:
    """Unused depreciation of earlier years can go against any head but salary (s.32(2))."""
    out = {row: used.get(pool, 0) for pool, row in business_losses.ROWS.items() if pool != "salary"}
    out |= {row: sum(used.get(pool, 0) for pool in POOLS[bucket]) for bucket, (_, row, _) in ROWS.items()}
    rest = used.get("other_heads", 0)
    for row in ("OthSrcExclRaceHorse", "HP", "OthSrcRaceHorse"):
        out[row] = max(0, min(rest, room[row]))
        rest -= out[row]
    if rest or sum(out.values()) != sum(used.values()):
        n.cannot.append("Depreciation of earlier years set off in an order that Schedule BFLA cannot show")
    return out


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
