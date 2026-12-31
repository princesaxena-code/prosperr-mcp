"""The portal's sums for ITR-2, and for the parts ITR-3 shares with it (checks_itr3.py). The numbers are those of the rules in reference/cbdt/validation_rules/itr2.txt."""
from .checks_shared import claimed, homes_add_up, schedules_add_up, settled
from .sums import added, at, listed, quarters

GAINS = {"20": ("InStcg20Per", "STCG20Per", "ShortTermUnder20Per"), "slab": ("InStcgAppRate", "STCGAppRate", "ShortTermUnderAppRate"), "12.5": ("InLtcg12_5Per", "LTCG12_5Per", "LongTermUnder12_5Per")}
SHORT, LONG = "ScheduleCGFor23.ShortTermCapGainFor23", "ScheduleCGFor23.LongTermCapGain23"


def sums(f: dict, r: dict) -> list[tuple[str, int, int]]:
    tax = f["PartB_TTI"]["ComputationOfTaxLiability"]
    usr, got = f["ScheduleVIA"]["UsrDeductUndChapVIA"], f["ScheduleVIA"]["DeductUndChapVIA"]
    return [*_salary(f), *homes_add_up(listed(f, "ScheduleHP.PropertyDetails")), ("House property", at(f, "ScheduleHP.TotalIncomeChargeableUnHP"), added(listed(f, "ScheduleHP.PropertyDetails"), "Rentdetails.IncomeOfHP")),
            *_sources(f), *_gains(f), *_losses(f), *_flat_rates(f), *_income(f), *_tax(f), *claimed(usr, got, at(f, "PartB-TI.GrossTotalIncome") - at(f, "PartB-TI.IncChargeTaxSplRate111A112")), *schedules_add_up(f, usr, got), *_paid(f),
            *settled(f["PartB_TTI"]["TaxPaid"], tax["AggregateTaxInterestLiability"], f["PartB_TTI"]["Refund"]["RefundDue"], r),
            ("Total income against the engine", at(f, "PartB-TI.TotalIncome"), r["total_income"]), ("Net tax against the engine", tax["NetTaxLiability"], r["net_tax"])]


def _salary(f: dict) -> list:
    s = f.get("ScheduleS")
    if not s:
        return []
    out = [("Gross salary", s["TotalGrossSalary"], added(s["Salaries"], "Salarys.GrossSalary")), ("Exempt allowances", s["AllwncExtentExemptUs10"], added(listed(s, "AllwncExemptUs10.AllwncExemptUs10Dtls"), "SalOthAmount")),
           ("Net salary", s["NetSalary"], s["TotalGrossSalary"] - s["AllwncExtentExemptUs10"] - at(s, "Increliefus89A")), ("Deductions from salary", s["DeductionUS16"], s["DeductionUnderSection16ia"] + s["EntertainmntalwncUs16ii"] + s["ProfessionalTaxUs16iii"]),
           ("Income from salary", s["TotIncUnderHeadSalaries"], max(0, s["NetSalary"] - s["DeductionUS16"]))]
    for i, x in enumerate(s["Salaries"], 1):
        x = x["Salarys"]
        out.append((f"Employer {i}", x["GrossSalary"], x["Salary"] + x["ValueOfPerquisites"] + x["ProfitsinLieuOfSalary"] + at(x, "IncomeNotified89A") + at(x, "IncomeNotifiedOther89A") + at(x, "IncomeNotifiedPrYr89A")))
        out += [(f"Employer {i}, {part}", added(listed(x, f"{part}.OthersIncDtls"), "OthAmount"), x[total]) for part, total in (("NatureOfSalary", "Salary"), ("NatureOfPerquisites", "ValueOfPerquisites"), ("NatureOfProfitInLieuOfSalary", "ProfitsinLieuOfSalary"))]
    if h := s.get("Section10_13A"):
        out.append(("House rent exemption", h["EligbleExmpAllwncUs13A"], max(0, min(h["ActlHRARecv"], h["ActlRentPaid10Per"], h["Sal40Or50Per"]))))  # rule 604
    return out


def _sources(f: dict) -> list:
    if not f.get("ScheduleOS"):
        return []
    s, x = f["ScheduleOS"], f["ScheduleOS"]["IncOthThanOwnRaceHorse"]
    parts = ("DividendGross", "InterestGross", "RentFromMachPlantBldgs", "Tot562x", "FamilyPension", "IncomeNotified89AOS", "IncomeNotifiedOther89AOS", "IncomeNotifiedPrYr89AOS")
    other = at(x, "SumRecdPrYrBusTRU562xii") + at(x, "SumRecdPrYrLifIns562xiii") + added(listed(x, "OthersInc.OthersIncDtls"), "OthAmount")
    d = x["Deductions"]
    return [("Other income at slab rates", x["GrossIncChrgblTaxAtAppRate"], sum(at(x, p) for p in parts) + other),  # 190
            ("Dividends", x["DividendGross"], at(x, "DividendOthThan22e") + at(x, "Dividend22e") + at(x, "Dividend22f")),  # 218
            ("Interest", x["InterestGross"], sum(at(x, p) for p in ("IntrstFrmSavingBank", "IntrstFrmTermDeposit", "IntrstFrmIncmTaxRefund", "NatofPassThrghIncome", "IntrstFrmOthers", "IntrstSec10XIFirstProviso", "IntrstSec10XISecondProviso",
                                                                 "IntrstSec10XIIFirstProviso", "IntrstSec10XIISecondProviso"))),  # 210
            ("Gifts", x["Tot562x"], sum(at(x, p) for p in ("Aggrtvaluewithoutcons562x", "Immovpropwithoutcons562x", "Immovpropinadeqcons562x", "Anyotherpropwithoutcons562x", "Anyotherpropinadeqcons562x"))),
            ("Deductions from other income", d["TotDeductions"], d["Expenses"] + at(d, "IntExp57") + d["DeductionUs57iia"] + d["Depreciation"]), ("Other income after deductions", x["BalanceNoRaceHorse"], x["GrossIncChrgblTaxAtAppRate"] - d["TotDeductions"]),
            ("Income from other sources", s["IncChargeable"], x["IncChargeableSpecialRates"] + max(0, x["BalanceNoRaceHorse"]) + max(0, at(s, "IncFromOwnHorse.BalanceOwnRaceHorse"))),
            ("Dividends by period", quarters(s, "DividendIncUs115BBDA"), at(x, "DividendOthThan22e") - at(d, "IntExp57")), ("Buy-backs by period", quarters(s, "DividendIncUs115BBDAaiii"), at(x, "Dividend22f")),  # 214, 588
            ("Lottery by period", quarters(s, "IncFrmLottery"), x["LtryPzzlChrgblUs115BB"]), ("Online games by period", quarters(s, "IncFrmOnGames"), at(x, "IncChrgblUs115BBJ"))]


def _box(name: str, x: dict, off: str = "", back: str = "") -> list:
    """A sale's working. `off` is an exemption taken off the gain, `back` a loss that does not count."""
    d = x["DeductSec48"]
    return [(f"{name}: costs", d["TotalDedn"], d["AquisitCost"] + d["ImproveCost"] + d["ExpOnTrans"]), (f"{name}: balance", x["BalanceCG"], x["FullConsideration"] - d["TotalDedn"]), (f"{name}: gain", x["CapgainonAssets"], x["BalanceCG"] - at(x, off) + at(x, back))]


def _gains(f: dict) -> list:
    if not f.get("ScheduleCGFor23"):
        return [("Gains by rate, without Schedule CG", sum(at(f, f"ScheduleCYLA.{row}.IncCYLA.IncOfCurYrUnderThatHead") for _, row, _ in GAINS.values()), 0)]
    st, lt, cg = at(f, SHORT), at(f, LONG), f["ScheduleCGFor23"]
    stt, bonds = [x["EquityMFonSTTDtls"] for x in listed(st, "EquityMFonSTT")], [x["Proviso112Applicabledtls"] for x in listed(lt, "Proviso112Applicable")]
    slab, other, shares = st["SaleOnOtherAssets"], at(lt, "SaleofAssetNADtls.SaleofAssetNA"), lt["SaleOfEquityShareUs112A"]
    lands = [(x, "STCGonImmvblPrprty", at(x, "DeductionUs54B")) for x in listed(st, "SaleofLandBuild.SaleofLandBuildDtls")] + [(x, "LTCGonImmvblPrprty", at(x, "ExemptionOrDednUs54.ExemptionGrandTotal")) for x in listed(lt, "SaleofLandBuild.SaleofLandBuildDtls")]
    back = {x["Rate"]: x["Amount"] for x in listed(st, "CapitalLossBuyBackShares.CapitalLossBuyBackSharesDtls")}
    out = []
    for x in stt:
        out += _box("Listed shares, short-term", x, back="LossSec94of7Or94of8")
    for x in bonds:
        out += _box("Listed securities, long-term", x, "DeductionUs54F")
    for name, x, off, ignored in (("Other assets, short-term", slab, "", "LossSec94of7Or94of8"), ("Other assets, long-term", other, "DeductionUs54F", "")):
        if x:
            out += [*_box(name, x, off, ignored), (f"{name}: unlisted shares", x["FullValueConsdSec50CA"], max(x["FullValueConsdRecvUnqshr"], x["FairMrktValueUnqshr"])),
                    (f"{name}: price", x["FullConsideration"], x["FullValueConsdSec50CA"] + x["FullValueConsdOthUnqshr"])]
    for x, name, exempt in lands:
        price = x["FullConsideration"] if x["PropertyValuation"] * 100 <= x["FullConsideration"] * 110 else x["PropertyValuation"]  # 175, 176
        out += [("Property: price that counts", x["FullConsideration50C"], price), ("Property: costs", x["TotalDedn"], x["AquisitCost"] + x["ExpOnTrans"] + (at(x, "ImproveCost") or at(x, "CostOfImprovements.TotalImprovecost"))),
                ("Property: balance", x["Balance"], x["FullConsideration50C"] - x["TotalDedn"]), ("Property: gain", x[name], x["Balance"] - exempt), ("Property: excess tax", at(x, "ExcessAmtSec1121a"), max(0, at(x, "TaxSec1121aiiB") - at(x, "TaxSec1121a")))]
        if "TotalDednForEiB" in x:
            out.append(("Property: costs with indexation", x["TotalDednForEiB"], x["AquisitCostIndex"] + x["ExpOnTrans"] + at(x, "CostOfImprovements.TotalindexImprovecost")))
    out += _listed_shares(f.get("Schedule112A"), shares)
    crypto = listed(f, "ScheduleVDA.ScheduleVDADtls")
    out += [("Crypto", at(f, "ScheduleVDA.TotIncCapGain"), sum(max(0, x["ConsidReceived"] - x["AcquisitionCost"]) for x in crypto)), ("Crypto in Schedule CG", cg["IncmFromVDATrnsf"], at(f, "ScheduleVDA.TotIncCapGain")),  # 179, 189
            ("Crypto by period", quarters(cg, "AccruOrRecOfCG.VDATrnsfGainsUnder30Per"), cg["IncmFromVDATrnsf"])]
    by_rate = {"20": added(stt, "CapgainonAssets") + back.get("STL20", 0), "slab": slab["CapgainonAssets"] + back.get("STLAR", 0) + added(listed(st, "SaleofLandBuild.SaleofLandBuildDtls"), "STCGonImmvblPrprty"),
               "12.5": added(bonds, "CapgainonAssets") + shares["CapgainonAssets"] + at(other or {}, "CapgainonAssets") + added(listed(lt, "SaleofLandBuild.SaleofLandBuildDtls"), "LTCGonImmvblPrprty") + at(lt, "CapitalLossBuyBackShares.TotalCapitalLossBuyBackShares")}
    exempt = sum(e for _, _, e in lands) + added(bonds, "DeductionUs54F") + shares["DeductionUs54F"] + at(other or {}, "DeductionUs54F")
    claimed_in_d = sum(added(rows, "AmtDeducted") for rows in (at(cg, "DeducClaimInfo") or {}).values() if isinstance(rows, list))
    return out + [("Short-term gains", st["TotalSTCG"], by_rate["20"] + by_rate["slab"]), ("Long-term gains", lt["TotalLTCG"], by_rate["12.5"]), ("Exemptions in Table D", claimed_in_d, exempt),  # 98, 99, 167
                  ("Schedule CG", cg["TotScheduleCGFor23"], cg["SumOfCGIncm"] + cg["IncmFromVDATrnsf"])] + _table_e(f, cg, by_rate)


def _listed_shares(s: dict | None, box: dict) -> list:
    if not s:
        return [("Listed shares without Schedule 112A", box["CapgainonAssets"], 0)]
    out = [("Listed shares: gain", box["BalanceCG"], s["Balance112A"]), ("Listed shares: after exemption", box["CapgainonAssets"], box["BalanceCG"] - box["DeductionUs54F"])]  # 134, 135
    for x in s["Schedule112ADtls"]:  # 85 to 89, 173
        out += [("Shares: cost that counts", x["CostAcqWithoutIndx"], max(x["AcquisitionCost"], x["LTCGBeforelowerB1B2"])), ("Shares: balance", x["Balance"], x["TotSaleValue"] - x["TotalDeductions"]), ("Shares: costs", x["TotalDeductions"], x["CostAcqWithoutIndx"] + x["ExpExclCnctTransfer"])]
        if x["ShareOnOrBefore"] == "BE":
            out.append(("Shares: value of January 2018", x["LTCGBeforelowerB1B2"], min(x["TotSaleValue"], x["TotFairMktValueCapAst"])))
    return out + [(f"Listed shares, total of {name}", s[total], added(s["Schedule112ADtls"], name)) for name, total in (("TotSaleValue", "SaleValue112A"), ("TotalDeductions", "Deductions112A"), ("Balance", "Balance112A"))]


def _table_e(f: dict, cg: dict, by_rate: dict[str, int]) -> list:
    e, columns = cg["CurrYrLosses"], {"20": "StclSetoff20Per", "slab": "StclSetoffAppRate", "12.5": "LtclSetOff12_5Per"}
    out = []
    for bucket, (row, cyla, by_period) in GAINS.items():
        x = e[row]
        out += [(f"Table E, {bucket}: income", x["CurrYearIncome"], max(0, by_rate[bucket])), (f"Table E, {bucket}: loss", e["InLossSetOff"][columns[bucket]], max(0, -by_rate[bucket])),  # 159, 160, 573 to 576
                (f"Table E, {bucket}: left", x["CurrYrCapGain"], x["CurrYearIncome"] - sum(v for k, v in x.items() if "etoff" in k or "etOff" in k)),  # 563
                (f"Table E, {bucket}: set off", e["TotLossSetOff"][columns[bucket]], sum(at(e[r], columns[bucket]) for r, _, _ in GAINS.values())),
                (f"Table E, {bucket}: loss left", e["LossRemainSetOff"][columns[bucket]], e["InLossSetOff"][columns[bucket]] - e["TotLossSetOff"][columns[bucket]]),  # 564
                (f"CYLA, {bucket}", at(f, f"ScheduleCYLA.{cyla}.IncCYLA.IncOfCurYrUnderThatHead"), x["CurrYrCapGain"]),  # 258, 567, 568
                (f"Table F, {bucket}", quarters(cg, f"AccruOrRecOfCG.{by_period}"), at(f, f"ScheduleBFLA.{cyla}.IncBFLA.IncOfCurYrAfterSetOffBFLosses"))]  # 170, 577, 578
    out.append(("Gains after losses", cg["SumOfCGIncm"], sum(e[row]["CurrYrCapGain"] for row, _, _ in GAINS.values())))
    return out + [("Short-term loss carried forward", at(f, "ScheduleCFL.CurrentAYloss.LossSummaryDetail.TotalSTCGPTILossCF"), _if_carried(f, e["LossRemainSetOff"]["StclSetoff20Per"] + e["LossRemainSetOff"]["StclSetoffAppRate"])),  # 272
                  ("Long-term loss carried forward", at(f, "ScheduleCFL.CurrentAYloss.LossSummaryDetail.TotalLTCGPTILossCF"), _if_carried(f, e["LossRemainSetOff"]["LtclSetOff12_5Per"]))]  # 273


def _if_carried(f: dict, loss: int) -> int:
    """A late return cannot carry these losses forward (s.80)."""
    return 0 if at(f, "PartA_GEN1.FilingStatus.ReturnFileSec") == 12 else loss


def _losses(f: dict) -> list:
    c, b, cfl, new = f["ScheduleCYLA"], f["ScheduleBFLA"], f.get("ScheduleCFL") or {}, at(f, "PartA_GEN1.FilingStatus.OptOutNewTaxRegime") == "N"
    rows = [(name, c[name]["IncCYLA"], at(b, f"{name}.IncBFLA")) for name in c if isinstance(c[name], dict) and "IncCYLA" in c[name]]
    house, other = max(0, -at(f, "ScheduleHP.TotalIncomeChargeableUnHP")), max(0, -at(f, "ScheduleOS.IncOthThanOwnRaceHorse.BalanceNoRaceHorse"))
    out = [("House loss", c["TotalCurYr"]["TotHPlossCurYr"], house), ("Loss from other sources", c["TotalCurYr"]["TotOthSrcLossNoRaceHorse"], other),  # 250, 251
           ("House loss set off", c["TotalLossSetOff"]["TotHPlossCurYrSetoff"], sum(at(x, "HPlossCurYrSetoff") for _, x, _ in rows)), ("Other loss set off", c["TotalLossSetOff"]["TotOthSrcLossNoRaceHorseSetoff"], sum(at(x, "OthSrcLossNoRaceHorseSetoff") for _, x, _ in rows)),
           ("House loss left", c["LossRemAftSetOff"]["BalHPlossCurYrAftSetoff"], 0 if new else house - c["TotalLossSetOff"]["TotHPlossCurYrSetoff"]),  # 254, 265
           ("House loss carried forward", at(cfl, "CurrentAYloss.LossSummaryDetail.TotalHPPTILossCF"), c["LossRemAftSetOff"]["BalHPlossCurYrAftSetoff"]),  # 274
           ("Salary in CYLA", at(c, "Salary.IncCYLA.IncOfCurYrUnderThatHead"), at(f, "ScheduleS.TotIncUnderHeadSalaries")), ("House in CYLA", at(c, "HP.IncCYLA.IncOfCurYrUnderThatHead"), max(0, at(f, "ScheduleHP.TotalIncomeChargeableUnHP"))),
           ("Other sources in CYLA", at(c, "OthSrcExclRaceHorse.IncCYLA.IncOfCurYrUnderThatHead"), max(0, at(f, "ScheduleOS.IncOthThanOwnRaceHorse.BalanceNoRaceHorse"))),
           ("Race horses in CYLA", at(c, "OthSrcRaceHorse.IncCYLA.IncOfCurYrUnderThatHead"), max(0, at(f, "ScheduleOS.IncFromOwnHorse.BalanceOwnRaceHorse"))),
           ("House loss set off in the new regime", new and c["TotalLossSetOff"]["TotHPlossCurYrSetoff"] or 0, 0), ("House loss set off above Rs 2 lakh", max(0, c["TotalLossSetOff"]["TotHPlossCurYrSetoff"] - 200000), 0)]  # 249, 264
    for name, x, y in rows:
        out.append((f"CYLA, {name}", x["IncOfCurYrAfterSetOff"], x["IncOfCurYrUnderThatHead"] - at(x, "HPlossCurYrSetoff") - at(x, "OthSrcLossNoRaceHorseSetoff") - at(x, "BusLossSetoff")))  # 256
        if y:
            out += [(f"BFLA, {name}: before", y["IncOfCurYrUndHeadFromCYLA"], x["IncOfCurYrAfterSetOff"]), (f"BFLA, {name}: after", y["IncOfCurYrAfterSetOffBFLosses"], y["IncOfCurYrUndHeadFromCYLA"] - at(y, "BFlossPrevYrUndSameHeadSetoff") - at(y, "BFUnabsorbedDeprSetoff"))]  # 238 to 246
    earlier = b["TotalBFLossSetOff"]["TotBFLossSetoff"]
    out += [("Earlier losses set off", earlier, sum(at(y, "BFlossPrevYrUndSameHeadSetoff") for _, _, y in rows if y)), ("Income after losses", b["IncomeOfCurrYrAftCYLABFLA"], sum(y["IncOfCurYrAfterSetOffBFLosses"] for _, _, y in rows if y)),  # 236, 237
            ("Earlier losses set off, in CFL", sum((at(cfl, "AdjTotBFLossInBFLA.LossSummaryDetail") or {}).values()), earlier)]  # 248
    for name in ("TotalHPPTILossCF", "TotalSTCGPTILossCF", "TotalLTCGPTILossCF", "OthSrcLossRaceHorseCF"):  # 275
        out.append((f"Earlier losses, {name}", at(cfl, f"TotalOfBFLossesEarlierYrs.LossSummaryDetail.{name}"), sum(at(x, f"CarryFwdLossDetail.{name}") for x in cfl.values())))
    return out


def _flat_rates(f: dict) -> list:
    rows = {x["SecCode"]: x["SplRateInc"] for x in listed(f, "ScheduleSI.SplCodeRateTax")}
    after = {k: at(f, f"ScheduleBFLA.{row}.IncBFLA.IncOfCurYrAfterSetOffBFLosses") for k, (_, row, _) in GAINS.items()}
    return [("Schedule SI", at(f, "ScheduleSI.TotSplRateInc"), sum(rows.values())), ("Tax in Schedule SI", at(f, "ScheduleSI.TotSplRateIncTax"), added(listed(f, "ScheduleSI.SplCodeRateTax"), "SplRateIncTax")),
            ("Short-term gains at 20% in SI", rows.get("1A", 0), after["20"]), ("Long-term gains in SI", rows.get("2A", 0) + rows.get("21", 0) + rows.get("22", 0), after["12.5"]),  # 581, 585
            ("Lottery in SI", rows.get("5BB", 0), at(f, "ScheduleOS.IncOthThanOwnRaceHorse.LtryPzzlChrgblUs115BB")), ("Online games in SI", rows.get("5BBJ", 0), at(f, "ScheduleOS.IncOthThanOwnRaceHorse.IncChrgblUs115BBJ")),
            ("Crypto in SI", rows.get("5BBH", 0), at(f, "ScheduleVDA.TotIncCapGain"))]


def _income(f: dict) -> list:
    i, g, o = f["PartB-TI"], at(f, "PartB-TI.CapGain"), at(f, "PartB-TI.IncFromOS")
    e, farm = at(f, "ScheduleCGFor23.CurrYrLosses") or {}, at(f, "ScheduleEI.NetAgriIncOrOthrIncRule7")
    return [("Salaries", i["Salaries"], at(f, "ScheduleS.TotIncUnderHeadSalaries")), ("House property in Part B", i["IncomeFromHP"], max(0, at(f, "ScheduleHP.TotalIncomeChargeableUnHP"))),  # 494, 495
            ("Short-term at 20%", g["ShortTerm"]["ShortTerm20Per"], at(e, "InStcg20Per.CurrYrCapGain")), ("Short-term at slab rates", g["ShortTerm"]["ShortTermAppRate"], at(e, "InStcgAppRate.CurrYrCapGain")), ("Long-term at 12.5%", g["LongTerm"]["LongTerm12_5Per"], at(e, "InLtcg12_5Per.CurrYrCapGain")),  # 497, 565, 566
            ("Capital gains", g["TotalCapGains"], g["ShortTerm"]["TotalShortTerm"] + g["LongTerm"]["TotalLongTerm"] + g["CapGains30Per115BBH"]), ("Crypto in Part B", g["CapGains30Per115BBH"], at(f, "ScheduleCGFor23.IncmFromVDATrnsf")),  # 514
            ("Other sources in Part B", o["TotIncFromOS"], at(f, "ScheduleOS.IncChargeable")), ("Total of the heads", i["TotalTI"], i["Salaries"] + i["IncomeFromHP"] + g["TotalCapGains"] + o["TotIncFromOS"] + at(i, "ProfBusGain.TotProfBusGain")),  # 491, 492
            ("Losses of the year", i["CurrentYearLoss"], sum(f["ScheduleCYLA"]["TotalLossSetOff"].values())), ("Balance after losses", i["BalanceAfterSetoffLosses"], i["TotalTI"] - i["CurrentYearLoss"]), ("Earlier losses", i["BroughtFwdLossesSetoff"], at(f, "ScheduleBFLA.TotalBFLossSetOff.TotBFLossSetoff") + at(f, "ScheduleBFLA.TotalBFLossSetOff.TotUnabsorbedDeprSetoff")),
            ("Gross total income", i["GrossTotalIncome"], i["BalanceAfterSetoffLosses"] - i["BroughtFwdLossesSetoff"]), ("Deductions in Part B", i["DeductionsUnderScheduleVIA"], at(f, "ScheduleVIA.DeductUndChapVIA.TotalChapVIADeductions")),  # 505, 509
            ("Total income", i["TotalIncome"], (i["GrossTotalIncome"] - i["DeductionsUnderScheduleVIA"] + 5) // 10 * 10), ("Income at special rates", i["IncChargeableTaxSplRates"], at(f, "ScheduleSI.TotSplRateInc")),  # 506, 374
            ("Farm income", i["NetAgricultureIncomeOrOtherIncomeForRate"], farm if farm > 5000 else 0), ("Aggregate income", i["AggregateIncome"], (max(0, i["TotalIncome"] - i["IncChargeableTaxSplRates"]) + i["NetAgricultureIncomeOrOtherIncomeForRate"]) if at(f, "PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.TaxAtNormalRatesOnAggrInc") else 0),  # 508, 512
            ("Losses for later years", i["LossesOfCurrentYearCarriedFwd"], sum((at(f, "ScheduleCFL.CurrentAYloss.LossSummaryDetail") or {}).values()))]  # 486


def _tax(f: dict) -> list:
    t = f["PartB_TTI"]["ComputationOfTaxLiability"]
    p, i = t["TaxPayableOnTI"], t["IntrstPay"]
    return [("Tax on total income", p["TaxPayableOnTotInc"], p["TaxAtNormalRatesOnAggrInc"] + p["TaxAtSpecialRates"] - p["RebateOnAgriInc"]), ("Tax at special rates", p["TaxAtSpecialRates"], at(f, "ScheduleSI.TotSplRateIncTax")),  # 523
            ("Tax after rebate", t["TaxPayableOnRebate"], p["TaxPayableOnTotInc"] - t["Rebate87A"]), ("Surcharge", t["TotalSurcharge"], t["Surcharge25ofSI"] + t["SurchargeOnAboveCrore"]), ("Tax with surcharge and cess", t["GrossTaxLiability"], t["TaxPayableOnRebate"] + t["TotalSurcharge"] + t["EducationCess"]),
            ("Cess", t["EducationCess"], (4 * (t["TaxPayableOnRebate"] + t["TotalSurcharge"]) + 50) // 100), ("Net tax", t["NetTaxLiability"], t["TaxPayAfterCreditUs115JD"] + at(t, "GrossTaxPay.TaxDeferredPayableCY") - at(t, "TaxRelief.TotTaxRelief")),  # 525, 541
            ("Interest and fee", i["TotalIntrstPay"], i["IntrstPayUs234A"] + i["IntrstPayUs234B"] + i["IntrstPayUs234C"] + i["LateFilingFee234F"]), ("Tax, interest and fee", t["AggregateTaxInterestLiability"], t["NetTaxLiability"] + i["TotalIntrstPay"])]  # 529, 530


def _paid(f: dict) -> list:
    x, own = f["PartB_TTI"]["TaxPaid"]["TaxesPaid"], "TaxDeductCreditDtls.TaxClaimedOwnHands"
    paid = listed(f, "ScheduleIT.TaxPayment")
    return [("TDS", x["TDS"], added(listed(f, "ScheduleTDS1.TDSonSalary"), "TotalTDSSal") + added(listed(f, "ScheduleTDS2.TDSOthThanSalaryDtls"), own) + added(listed(f, "ScheduleTDS3.TDS3onOthThanSalDtls"), own)),
            ("TCS", x["TCS"], added(listed(f, "ScheduleTCS.TCS"), "TCSClaimedThisYearDtls.TCSAmtCollOwnHand")), ("Advance tax", x["AdvanceTax"], sum(p["Amt"] for p in paid if p["DateDep"] <= "2026-03-31")),  # 521
            ("Self-assessment tax", x["SelfAssessmentTax"], sum(p["Amt"] for p in paid if p["DateDep"] > "2026-03-31"))]  # 520
