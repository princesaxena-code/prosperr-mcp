"""ITR-3 has most schedules of ITR-2, with other names in places. The builders write ITR-2's names; here they are turned into ITR-3's."""
SHORT_LAND, LONG_LAND = "STCGonImmvblPrprty", "LTCGonImmvblPrprty"


def _exemption(section: str, amount: int) -> dict:
    return {"ExemptionOrDednUs54Dtls": [{"ExemptionSecCode": section, "ExemptionAmount": amount}] if amount else None, "ExemptionGrandTotal": amount}


def _renamed(x: dict, names: dict[str, str]) -> dict:
    return {names.get(k, k): v for k, v in x.items()}


def gains(schedules: dict) -> dict:
    """Schedules CG, 112A and VDA."""
    out = dict(schedules)
    if cg := schedules.get("ScheduleCGFor23"):
        out["ScheduleCGFor23"] = {**cg, "ShortTermCapGainFor23": _short(cg["ShortTermCapGainFor23"]), "LongTermCapGain23": _long(cg["LongTermCapGain23"]), "DeducClaimInfo": cg.get("DeducClaimInfo") or {"TotDeductClaim": 0}}
    if listed := schedules.get("Schedule112A"):
        rows = [_renamed(x, {"LTCGBeforelowerB1B2": "LTCGBeforelower6and11"}) for x in listed["Schedule112ADtls"]]
        out["Schedule112A"] = {**{k: v for k, v in listed.items() if k != "TotalBalance112A"}, "Schedule112ADtls": rows}
    if crypto := schedules.get("ScheduleVDA"):
        out["ScheduleVDA"] = {**crypto, "TotIncBusiness": 0}
    return out


def _short(st: dict) -> dict:
    land = [{**{k: v for k, v in x.items() if k not in (SHORT_LAND, "DeductionUs54B")}, "ExemptionOrDednUs54": _exemption("54B", x["DeductionUs54B"]), "CapgainonAssets": x[SHORT_LAND]} for x in st["SaleofLandBuild"]["SaleofLandBuildDtls"]]
    return {**st, "SaleofLandBuild": {"SaleofLandBuildDtls": land}}


def _long(lt: dict) -> dict:
    slump = dict.fromkeys(("FMV11UAEii", "FMV11UAEiii", "FullConsideration", "NetWorthOfDivision", "SlumpBalance", "CapgainonAssets"), 0)  # the format wants the box, though nothing was sold so
    out = {**lt, "SlumpSaleInLtcgDtls": {"SlumpSaleInLtcg": {**slump, "ExemptionOrDednUs54": _exemption("", 0)}}}
    if land := lt.get("SaleofLandBuild"):
        out["SaleofLandBuild"] = {**land, "SaleofLandBuildDtls": [_renamed(x, {LONG_LAND: "CapgainonAssets", LONG_LAND + "BE": "CapgainonAssets_1ea"}) for x in land["SaleofLandBuildDtls"]]}
    other = lt["SaleofAssetNADtls"]["SaleofAssetNA"]
    out["SaleofAssetNADtls"] = {"SaleofAssetNA": {**{k: v for k, v in other.items() if k != "DeductionUs54F"}, "ExemptionOrDednUs54": _exemption("54F", other["DeductionUs54F"])}}
    return out


def sources(s: dict) -> dict:
    """Schedule OS: the second period of the year has another name, except for online games."""
    return {k: {"DateRange": _renamed(v["DateRange"], {"Upto15Of9": "Up16Of6To15Of9"})} if isinstance(v, dict) and "DateRange" in v and k != "IncFrmOnGames" else v for k, v in s.items()}


PART_B = ("80C", "80CCC", "80CCDEmployeeOrSE", "80CCD1B", "80CCDEmployer", "80D", "80DD", "80DDB", "80E", "80EE", "80EEA", "80EEB", "80G", "80GG", "80GGA", "80GGC")
PART_CA_D = ("Section80TTA", "Section80TTB", "Section80U", "AnyOthSec80CCH")


def deductions(via: dict) -> dict:
    """Schedule VI-A, with a total for each part of the chapter."""
    def parts(x: dict) -> dict:
        part_b, rest = sum(x.get(f"Section{k}", 0) for k in PART_B), sum(x.get(k, 0) for k in PART_CA_D)
        room = x["TotalChapVIADeductions"]  # no more than the income: part B takes it first
        return {**x, "TotPartBchapterVIA": min(part_b, room), "TotPartCchapterVIA": 0, "TotPartCAandDchapterVIA": min(rest, room - min(part_b, room))}
    return {k: parts(v) for k, v in via.items()}


def tax(t: dict) -> dict:
    """The tax up to cess stands inside the first box."""
    inside = ("Rebate87A", "TaxPayableOnRebate", "Surcharge25ofSI", "SurchargeOnAboveCrore", "Surcharge25ofSIBeforeMarginal", "SurchargeOnAboveCroreBeforeMarginal", "TotalSurcharge", "EducationCess", "GrossTaxLiability")
    return {**{k: v for k, v in t.items() if k not in inside}, "TaxPayableOnTI": {**t["TaxPayableOnTI"], **{k: t[k] for k in inside}},
            "TaxPayableOnDeemedTI": dict.fromkeys(("TaxDeemedTISec115JC", "SurchargeOnAboveCrore", "EducationCess", "TotalTax"), 0)}
