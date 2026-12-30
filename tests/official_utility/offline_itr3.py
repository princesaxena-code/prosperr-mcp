"""Types one of our ITR-3 taxpayers into the department's offline utility and lines up the results. The parts that ITR-3 shares with ITR-2 come from
offline_itr2.py; here are the business head, depreciation, business losses and the deductions of units."""
from fractions import Fraction

from prosperr.common import nearest

from . import offline, offline_itr2
from .offline_itr2 import GEN, INCOME, OTHER, TAX, VIA

BP, HEAD, PL = "ITR3ScheduleBP.BusinessIncOthThanSpec.", "ITR3ScheduleBP.", "PARTA_PL."
ON_INCOME, LEFT = TAX + "TaxPayableOnTI.", "ScheduleCFL.CurrentAYloss.LossSummaryDetail."
LINES = offline_itr2.LINES | {
    "total_deductions": "deductions", "rebate_87A": ON_INCOME + "Rebate87A",
    "tax_after_rebate": ON_INCOME + "TaxPayableOnRebate", "surcharge": ON_INCOME + "TotalSurcharge", "cess": ON_INCOME + "EducationCess", "minimum_tax": TAX + "TaxPayableOnDeemedTI.TotalTax",
    "depreciation": "ScheduleDEP.SummaryFromDeprSch.TotalDepreciation", "business_income": HEAD + "IncChrgUnHdProftGain",
    "business_loss_left": LEFT + "BusLossOthThanSpecLossCF", "speculation_loss_left": LEFT + "LossFrmSpecBusCF", "specified_loss_left": LEFT + "LossFrmSpecifiedBusCF",
    "closing_values": "closing", "minimum_tax_income": "ScheduleAMT.AdjustedUnderSec115JC"}
DEDUCTIONS = [INCOME + "DeductionsUndSchVIADtl.TotDeductUndSchVIA", INCOME + "DeductionsUnder10Aor10AA"]
BLOCKS = {("plant", rate): f"ScheduleDPM.PlantMachinery.Rate{rate}." for rate in (15, 30, 40, 45)} | {("building", rate): f"ScheduleDOA.Building.Rate{rate}." for rate in (5, 10, 40)} | {
    ("furniture", 10): "ScheduleDOA.FurnitureFittings.Rate10.", ("intangible", 25): "ScheduleDOA.IntangibleAssets.Rate25.", ("ship", 20): "ScheduleDOA.Ships.Rate20."}
CLOSING = [start + "DepreciationDetail.WDVLastDay" for start in BLOCKS.values()]
# {our pool: its row in the loss tables}
ROWS = {"salary": "Salary", "business": "BusProfExclSpecProf", "speculation": "SpeculativeInc", "specified": "SpecifiedInc", "short_term_slab": "STCGAppRate",
        "short_term_111A": "STCG20Per", "long_term_112": "LTCG12_5Per", "long_term_112A": "LTCG12_5Per"}
HEADS = ("business", "speculation", "specified")
# {our kind of loss: (table, column)}
COLUMNS = {"house_property_loss": ("CYLA", "HPlossCurYrSetoff"), "other_sources_loss": ("CYLA", "OthSrcLossNoRaceHorseSetoff"), "business_loss": ("CYLA", "BusLossSetoff"),
           "this_years_depreciation": ("CYLA", "BusLossSetoff"), "earlier_depreciation": ("BFLA", "BFUnabsorbedDeprSetoff")} | {
    f"earlier_{kind}_loss": ("BFLA", "BFlossPrevYrUndSameHeadSetoff") for kind in ("short_term", "long_term", "race_horses", "business", "speculation", "specified")}


def _regime(r) -> dict:
    old = r["regime"] == "old"
    names = ("OptOldRegimeCurrAY", "F10IEACurrAYOldRegime", "F10IEACurrAYNewRegime", "F10IEAEarlierAYNewRegime")
    return {GEN + "FilingStatus." + name: value for name, value in zip(names, ("Y", "Y", "", "") if old else ("N", "", "", ""))}


def _assets(t, r) -> dict:
    """The gain u/s 50, the private part and additional depreciation are typed in the form too: they come from the engine."""
    data = {}
    for b, worked in zip(t.businesses, r["business"]["businesses"]):
        for x, closing in zip(b.asset_blocks, worked["closing_values"]):
            start = BLOCKS[x.kind, x.rate_percent] + "DepreciationDetail."
            used = [a for a in x.bought if a.put_to_use_on and not (a.for_specified_business and r["regime"] == "old")]
            data |= {start + "WDVFirstDay": x.opening_value, start + "AdditionsGrThan180Days": sum(a.allowed_cost for a in used if a.full_rate),
                     start + "AdditionsLessThan180Days": sum(a.allowed_cost for a in used if not a.full_rate), start + "RealizationTotalPeriod": sum(s.amount for s in x.sold)}
            gain = sum(s.amount - s.selling_expenses for s in x.sold) - x.opening_value - sum(a.allowed_cost for a in x.bought)
            data[start + "CapGainUs50"] = gain if x.sold and (gain > 0 or x.nothing_left) else 0
    return data


def _businesses(t, r) -> tuple[dict, dict]:
    """(typed, fixed)"""
    lines = list(zip(t.businesses, r["business"]["businesses"]))
    of = {kind: [(b, x) for b, x in lines if (b.kind if b.kind in HEADS else "business") == kind] for kind in HEADS}

    def total(kind: str, *names: str) -> int:
        return sum(sum(x[name].values()) if isinstance(x[name], dict) else x[name] for _, x in of[kind] for name in names)
    firms, presumed = r["business"], r["business"]["presumptive"]
    typed = {BP + "NetPLFromSpecifiedBus": total("specified", "profit_in_books"), BP + "OthItemDisallowUs28To44DA": total("business", "not_allowed", "added_income"),
             BP + "AnyOthAmtAllDeduct": total("business", "also_allowed"), BP + "AnyOthIncNotInclInOthers": firms["interest_and_pay_from_firms"],
             BP + "IncRecCredPLOthHeadDtls.CapitalGains": -total("business", "taxed_elsewhere_or_exempt"),
             HEAD + "SpecBusinessInc.AdditionUs28to44DA": total("speculation", "not_allowed", "added_income"), HEAD + "SpecBusinessInc.DeductUs28to44DA": total("speculation", "also_allowed"),
             HEAD + "SpecifiedBusinessInc.AddSec28to44DA": total("specified", "not_allowed", "added_income"),
             HEAD + "SpecifiedBusinessInc.DedSec28to44DAOTDedSec35AD": total("specified", "also_allowed"), HEAD + "SpecifiedBusinessInc.DeductionUs35AD": total("specified", "capital_35AD")}
    speculation = total("speculation", "profit_in_books")
    fixed = {PL + "DebitsToPL.PBT": total("business", "profit_in_books") + total("specified", "profit_in_books"), PL + "DebitsToPL.DepreciationAmort": total("business", "depreciation_in_books"),
             PL + "NetIncomeFrmSpecActivity": speculation, BP + "NetPLFromSpecBus": speculation, PL + "PersumptiveInc44AD.TotPersumptiveInc44AD": presumed["44AD"],
             PL + "PersumptiveInc44ADA.TotPersumptiveInc44ADA": presumed["44ADA"], PL + "TotalPrsumptvIncUs44E": presumed["44AE"]}
    return typed, fixed


def _earlier_losses(t) -> dict:
    data = {}
    for y in t.losses_brought_forward:
        year, on_time = int(y.assessment_year[:4]), y.return_filed_on_time
        name = {2018: "FromPrevYrToAY", 2019: "CurrentAssmntYear"}.get(year, f"CurrentAssmntYear{year + 1}")
        start, business = f"ScheduleCFL.LossCF{name}.CarryFwdLossDetail.", y.business if on_time else 0
        data |= {start + "BrtFwdBusLoss": business, start + "AdjustAccTax115BACAmt": min(business, y.business_from_deductions_barred_in_new_regime),
                 start + "TotalHPPTILossCF": y.house_property}
        if on_time:
            data |= {start + "TotalLTCGPTILossCF": y.long_term, start + "TotalSTCGPTILossCF": y.short_term}
        if on_time and year >= 2022:
            data |= {start + "LossFrmSpecBusCF": y.speculation, start + "OthSrcLossRaceHorseCF": y.race_horses}
    specified = sum(x.amount for x in t.specified_losses_brought_forward if x.return_filed_on_time)
    return data | {"ScheduleCFL.LossCFFromPrev2ndYearFromAY.CarryFwdLossDetail.LossFrmSpecifiedBusCF": specified}


def _split_other_heads(r, amount: int, taken: dict, kind: str) -> dict:
    """Our pool other_heads has house, race horse and other income: the form has a row for each. Interest and dividend come last."""
    sources = max(0, r["other_sources"]["income_from_other_sources"])
    room = {"HP": max(0, r["income_from_house_property"]), "OthSrcRaceHorse": max(0, r["race_horses"]), "OthSrcExclRaceHorse": sources}
    order = {"house_property_loss": ("OthSrcRaceHorse", "OthSrcExclRaceHorse"), "other_sources_loss": ("OthSrcRaceHorse", "HP")}.get(kind, ("HP", "OthSrcRaceHorse", "OthSrcExclRaceHorse"))
    out = {}
    for row in order:
        out[row] = min(amount, max(0, room[row] - taken.get(row, 0)))
        taken[row] = taken.get(row, 0) + out[row]
        amount -= out[row]
    return out


def _our_set_off(r) -> tuple[dict, dict]:
    """(typed, fixed): our shares of each loss, typed over the utility's own order, as its editing option allows."""
    against = r["losses_set_off_against"]
    data = {name + ".EditAutopoulatedDetail": "Y" for name in ("ScheduleCGFor23", "ScheduleCYLA", "ScheduleBFLA", "ScheduleSI")}
    for pool, amount in against.get("short_term_loss", {}).items():
        field = {"short_term_111A": "InStcg20Per.StclSetoffAppRate", "short_term_slab": "InStcgAppRate.StclSetoff20Per"}.get(pool, "InLtcg12_5Per.StclSetoff20Per")
        name = "ScheduleCGFor23.CurrYrLosses." + field
        data[name] = data.get(name, 0) + amount
    in_head, taken = dict.fromkeys(HEADS, 0), {}
    # What earlier house and race horse losses use must still be there after the losses that can go anywhere.
    for kind, row in (("earlier_house_property_loss", "HP"), ("earlier_race_horses_loss", "OthSrcRaceHorse")):
        taken[row] = sum(against.get(kind, {}).values())
    for kind, (table, column) in COLUMNS.items():
        for pool, amount in against.get(kind, {}).items():
            if kind in ("business_loss", "this_years_depreciation") and pool in HEADS:
                in_head[pool] += amount
                continue
            rows = {"OthSrcRaceHorse": amount} if kind == "earlier_race_horses_loss" else _split_other_heads(r, amount, taken, kind) if pool == "other_heads" else {ROWS[pool]: amount}
            for row, part in rows.items():
                name = f"Schedule{table}.{row}.Inc{table}.{column}"
                data[name] = data.get(name, 0) + part
    start = HEAD + "BusSetoffCurrYr."
    return data, {start + "SpeculativeInc.BusLossSetoff": in_head["speculation"], start + "SpecifiedInc.BusLossSetoff": in_head["specified"]}


def _deductions(t, r) -> tuple[dict, dict]:
    d = r["deductions_chapter_via"]
    worked = {"80-IA": "Schedule80_IA.TotSchedule80_IA", "80-IAB": VIA + "Section80IAB", "80-IB": "Schedule80_IB.TotSchedule80_IB", "80-IBA": VIA + "Section80IBA",
              "80-IE": "Schedule80_IC.TotSchedule80_IC", "80JJA": VIA + "Section80JJA", "80JJAA": VIA + "Section80JJAA"}
    qqb, rrb = d.get("80QQB", 0), d.get("80RRB", 0)
    most = t.other_sources.other + t.royalty_in_business_income  # the engine limits the two to the royalty
    qqb = min(qqb, most)
    at_once = 0 if r["regime"] == "new" else sum(x["capital_35AD"] for x in r["business"]["businesses"])
    normal = sum(nearest(Fraction(a.allowed_cost * x.rate_percent * (1 if a.full_rate else Fraction(1, 2))) / 100) for b in t.businesses for x in b.asset_blocks
                 for a in x.bought if a.for_specified_business) if at_once else 0
    return {"ScheduleAMT.AdjustmentSec115JC.DeductClaimSec35AD": max(0, at_once - normal)} | {field: d.get(section, 0) for section, field in worked.items()} | {VIA + "Section80QQB": qqb, VIA + "Section80RRB": min(rrb, most - qqb)} | {"Schedule10AA.DeductSEZ.DedUs10Detail.TotalDedUs10Sub": d.get("10AA", 0)}


def case(t, r, our_set_off: bool) -> dict:
    shared = offline_itr2.case(t, r, False)
    data = {field: value for field, value in shared["data"].items() if not field.endswith("OptOutNewTaxRegime") and not field.startswith("ScheduleCFL.")}
    typed, fixed = _businesses(t, r)
    fixed |= {field: data[field] for field in shared["fixed"]} | _regime(r) | _deductions(t, r)
    fixed |= {TAX + "CreditUS115JD": r["minimum_tax_credit_used"], OTHER + "IncomeNotifiedOther89AOS": 0, OTHER + "IncomeNotifiedPrYr89AOS": 0}  # blank text for a family
    if our_set_off:
        shares, in_head = _our_set_off(r)
        typed |= shares | {"ScheduleSI.SplCodeRateTax": offline_itr2._rate_rows(r, True)}
        fixed |= in_head
    old_depreciation = sum(x.amount - (x.from_deductions_barred_in_new_regime if r["regime"] == "new" else 0) for x in t.depreciation_brought_forward)
    fixed["ITR3ScheduleUD.TotCurYrdepritSetoffInc"] = sum(r["losses_set_off_against"].get("earlier_depreciation", {}).values()) if our_set_off else old_depreciation
    data["ScheduleVDA.ScheduleVDADtls"] = [x | {"HeadUndIncTaxed": "CG"} for x in data["ScheduleVDA.ScheduleVDADtls"]]
    data["ScheduleSI.SplCodeRateTax"] = [x | ({"SplRateIncTax": 0} if x["SecCode"] in ("DTAAOS", "DTAASTCG", "DTAALTCG", "1") else {}) for x in typed.pop("ScheduleSI.SplCodeRateTax", data["ScheduleSI.SplCodeRateTax"])]
    data["ScheduleOS.DividendIncUs115BBDA.DateRange.Upto15Of6"] = t.other_sources.dividend if t.is_resident else 0
    data |= _assets(t, r) | _earlier_losses(t) | typed | fixed
    return shared | {"form": "itr3", "data": data, "fixed": list(fixed), "want": [*(x for x in LINES.values() if x not in ("closing", "deductions")), *DEDUCTIONS, *CLOSING]}


def ours(r) -> dict:
    b, left = r["business"], r["losses_carried_forward"]
    return offline_itr2.ours(r) | {
        "minimum_tax_income": r["minimum_tax"]["adjusted_total_income"],
        "depreciation": sum(x["depreciation"] for x in b["businesses"]), "closing_values": sum(sum(x["closing_values"]) for x in b["businesses"]),
        "business_income": b["ordinary_profit_or_loss"] - b["depreciation_not_absorbed"] + max(0, b["speculation_profit_or_loss"]) + max(0, b["specified_business_profit_or_loss"]),
        "business_loss_left": left["business"] + left["depreciation"], "speculation_loss_left": left["speculation"], "specified_loss_left": left["specified"]}


def interest_case(t, r, short_term: list, long_term: list) -> dict:
    """As offline.itr2(), with the business income and what moves the due date. Some fields have other names in this form."""
    like_itr2, on_income = offline.itr2(t, r, short_term, long_term), "PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI."
    general, business, presumed = "PartA_GEN1.FilingStatus.", "ITR3ScheduleBP.", r["business"]["presumptive"]
    moved = {"PartB_TTI.ComputationOfTaxLiability." + name: on_income + name for name in ("Rebate87A", "TaxPayableOnRebate", "TotalSurcharge")}
    moved |= {"ScheduleOS.DividendIncUs115BBDA.DateRange.Upto15Of9": "ScheduleOS.DividendIncUs115BBDA.DateRange.Up16Of6To15Of9", general + "OptOutNewTaxRegime": general + "OptOldRegimeCurrAY"}
    data = {moved.get(field, field): value for field, value in like_itr2["data"].items()}
    data |= {general + "F10IEACurrAYOldRegime": "Y" if r["regime"] == "old" else "", general + "IncFrmBusOrProf": "Y", general + "ReturnFileSec": 11 if str(t.filing_date) <= r["due_date"] else 12,
             business + "IncChrgUnHdProftGain": ours(r)["business_income"], "PartA_GEN2.AuditInfo.LiableSec44ABflg": "Y" if r["audit_needed"] else "N",
             "PartA_GEN2.AuditInfo.LiableSec92Eflg": "Y" if t.audit.transfer_pricing_report else "N",
             "ScheduleIF.PartnerFirmDetails": [{"IsLiableToAudit": "Y" if f.firm_is_audited else "N", "Sec92EFirmFlag": "Y" if f.firm_has_transfer_pricing_report else "N"} for f in t.firms]}
    part = business + "BusinessIncOthThanSpec.ProfitLossInclRefrdSec.ProfitLossUs"
    return like_itr2 | {"form": "itr3", "data": data | {part + section: presumed[section] for section in ("44AD", "44ADA")}}


def differences(r, u: dict) -> dict:
    """{line: (ours, the utility's)} where they are more than Rs 6 apart, or Rs 10 for the net tax."""
    u, mine = u | {"closing": sum(u[field] for field in CLOSING), "deductions": sum(u[field] for field in DEDUCTIONS)}, ours(r)
    deferred = LINES["startup_share_tax_put_off"]
    u[deferred] = min(u[deferred], r["tax_with_cess"] if not mine["minimum_tax"] else u[deferred])
    lines = [line for line in LINES if line != "minimum_tax_income" or mine["minimum_tax"]]  # without minimum tax this income has no use
    found = {line: (mine[line], u[LINES[line]]) for line in lines if abs(mine[line] - u[LINES[line]]) > (10 if line == "net_tax" else 6)}
    farm = [found.get(line, (0, 0)) for line in ("tax_at_slab_rates", "relief_on_agricultural_income")]
    if "tax_after_rebate" not in found and abs((farm[0][0] - farm[0][1]) - (farm[1][0] - farm[1][1])) <= 6:
        # With other income up to the exemption limit, one shows tax on farm income and the same relief, and the other shows neither.
        found = {line: x for line, x in found.items() if line not in ("tax_at_slab_rates", "relief_on_agricultural_income")}
    return found


def known(t, r) -> tuple:
    """The lines the utility is known to work out differently for this person: rule_checker/results/2025-26/FINDINGS.md lists the reasons."""
    lines, d = offline_itr2.known(t, r), r["deductions_chapter_via"]
    if r["minimum_tax"]["tax"]:  # its marginal relief starts from a base tax of 0 in the old regime; the ITR-2 app and the Excel ITR-3 have it right
        lines += ("minimum_tax", "startup_share_tax_put_off", "net_tax")
        if r["total_income"] <= sum(x["income"] for x in r["tax_at_special_rates"].values()) + 10:
            lines += ("minimum_tax_income",)  # it adds back all the deductions on units, even the part that did not fit into the income
    if "interest_194LC_9" in r["tax_at_special_rates"] and r["total_income"] > 5000000:  # its marginal relief forgets the tax on this one kind of interest
        lines += offline_itr2.AFTER_SURCHARGE
    royalty_beside_44ada = r["business"]["presumptive"]["44ADA"] and (d.get("80QQB") or d.get("80RRB"))  # the Excel ITR-3 leaves out 44ADA, the app does not
    old_plant_in_new_regime = r["regime"] == "new" and d.get("80JJAA") and any(  # the form takes all depreciation from the ordinary business
        a.for_specified_business for b in t.businesses for x in b.asset_blocks for a in x.bought)
    if royalty_beside_44ada or old_plant_in_new_regime:
        after = list(LINES).index("total_deductions")
        lines += tuple(list(LINES)[after:])
    return lines
