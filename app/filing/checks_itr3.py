"""The portal's sums for ITR-3. What it shares with ITR-2 is read under ITR-2's names and checked there; here are the accounts, the business head,
depreciation and business losses. The numbers are those of the rules in reference/cbdt/validation_rules/itr3.txt."""
from . import checks_itr2
from .sums import added, at, listed

BP, HEAD, PL, OI = "ITR3ScheduleBP.BusinessIncOthThanSpec", "ITR3ScheduleBP", "PARTA_PL", "PARTA_OI"
BLOCKS = [("ScheduleDPM", "PlantMachinery", f"Rate{r}", r, f"PlantMachinerySummary.DeprBlockTot{r}Percent") for r in (15, 30, 40, 45)] + [("ScheduleDOA", "Building", f"Rate{r}", r, f"BuildingSummary.DeprBlockTot{r}Percent") for r in (5, 10, 40)] + [
    ("ScheduleDOA", "FurnitureFittings", "Rate10", 10, "FurnitureSummary"), ("ScheduleDOA", "IntangibleAssets", "Rate25", 25, "IntangibleAssetSummary"), ("ScheduleDOA", "Ships", "Rate20", 20, "ShipsSummary")]


def sums(f: dict, r: dict) -> list[tuple[str, int, int]]:
    return checks_itr2.sums(_as_itr2(f), r) + _accounts(f) + _balance_sheet(f) + _head(f, r) + _other_information(f) + _depreciation(f) + _losses(f) + _firms(f)


def _as_itr2(f: dict) -> dict:
    """The same file with ITR-2's names, where ITR-3 has others."""
    status, tax, i = f["PartA_GEN1"]["FilingStatus"], f["PartB_TTI"]["ComputationOfTaxLiability"], f["PartB-TI"]
    old = "Y" in (status.get("OptOldRegimeCurrAY"), status.get("F10IEACurrAYOldRegime")) or status.get("F10IEAEarlierAYNewRegime") == "N" and status.get("F10IEACurrAYNewRegime") != "Y"
    out = {**f, "PartA_GEN1": {**f["PartA_GEN1"], "FilingStatus": {**status, "OptOutNewTaxRegime": "Y" if old else "N"}}, "PartB-TI": {**i, "DeductionsUnderScheduleVIA": at(i, "DeductionsUndSchVIADtl.TotDeductUndSchVIA")},
           "PartB_TTI": {**f["PartB_TTI"], "ComputationOfTaxLiability": {**tax["TaxPayableOnTI"], **tax}}}
    if cg := f.get("ScheduleCGFor23"):
        st, lt = cg["ShortTermCapGainFor23"], cg["LongTermCapGain23"]
        short = [{**x, "STCGonImmvblPrprty": x["CapgainonAssets"], "DeductionUs54B": at(x, "ExemptionOrDednUs54.ExemptionGrandTotal")} for x in listed(st, "SaleofLandBuild.SaleofLandBuildDtls")]
        long = [{**x, "LTCGonImmvblPrprty": x["CapgainonAssets"]} for x in listed(lt, "SaleofLandBuild.SaleofLandBuildDtls")]
        other = at(lt, "SaleofAssetNADtls.SaleofAssetNA")
        out["ScheduleCGFor23"] = {**cg, "ShortTermCapGainFor23": {**st, "SaleofLandBuild": {"SaleofLandBuildDtls": short}}, "LongTermCapGain23": {
            **lt, "SaleofLandBuild": {"SaleofLandBuildDtls": long}, "SaleofAssetNADtls": {"SaleofAssetNA": {**other, "DeductionUs54F": at(other, "ExemptionOrDednUs54.ExemptionGrandTotal")} if other else None}}}
    if s := f.get("Schedule112A"):
        out["Schedule112A"] = {**s, "Schedule112ADtls": [{**x, "LTCGBeforelowerB1B2": x.get("LTCGBeforelower6and11", 0)} for x in s["Schedule112ADtls"]]}
    return out


def _accounts(f: dict) -> list:
    t, p, c, d, x = f.get("TradingAccount") or {}, f[PL], at(f, f"{PL}.CreditsToPL"), at(f, f"{PL}.DebitsToPL"), at(f, f"{PL}.NoBooksOfAccPL")
    ad, ada, cars = at(p, "PersumptiveInc44AD") or {}, at(p, "PersumptiveInc44ADA") or {}, listed(p, "GoodsDtlsUs44AE")
    spent = sum(_leaves(v) for k, v in d.items() if k not in ("PBIDTA", "PBT", "DepreciationAmort", "InterestExpdrtDtls", "OtherExpensesDtls"))
    gross = at(t, "TardingAccTotCred") - at(t, "OpngStckOfFinishedStcks") - at(t, "Purchases") - at(t, "DirectExpenses") - at(t, "DirectExpensesTotal")
    out = [("Trading account: receipts", at(t, "TotRevenueFrmOperations"), at(t, "SaleOfGoods") + at(t, "SaleOfServices") + at(t, "GrossRcptFromProfession")), ("Trading account: gross profit", at(t, "GrossProfitFrmBusProf"), gross),
           ("Trading account: profit on futures above their turnover", max(0, at(t, "IncomeFutureTrd") - at(t, "TurnoverFutureTrd")), 0),  # 78
           ("Gross profit in the profit and loss account", c["GrossProfitTrnsfFrmTrdAcc"], at(t, "GrossProfitFrmBusProf") + at(t, "IncomeFutureTrd")),
           ("Other income in the accounts", at(c, "OthIncome.TotOthIncome"), sum(v for k, v in c["OthIncome"].items() if isinstance(v, int) and k not in ("TotOthIncome", "AmtofInterest", "AmtofRem"))), ("Other income by line", at(c, "OthIncome.MiscOthIncome"), added(listed(c, "OthIncome.OtherIncDtls"), "Amount") + at(c, "OthIncome.AmtofInterest") + at(c, "OthIncome.AmtofRem")),
           ("Credits to the account", c["TotCreditsToPL"], c["GrossProfitTrnsfFrmTrdAcc"] + at(c, "OthIncome.TotOthIncome")), ("Other expenses by line", at(d, "OtherExpenses"), added(listed(d, "OtherExpensesDtls"), "Amount")),
           ("Profit before interest and depreciation", d["PBIDTA"], c["TotCreditsToPL"] - spent), ("Profit before tax", d["PBT"], d["PBIDTA"] - at(d, "InterestExpdrtDtls.InterestExpdr") - d["DepreciationAmort"]),
           ("Without books: receipts", at(x, "GrossReceipt"), at(x, "GrsRcptAccPayeeOrBankMode") + at(x, "GrsRcptOtherMode")), ("Without books: profit", at(x, "NetProfit"), at(x, "GrossProfit") - at(x, "Expenses")),
           ("Without books: fees", at(x, "GrossReceiptPrf"), at(x, "GrsRcptAccPayeeOrBankModePrf") + at(x, "GrsRcptOtherModePrf")), ("Without books: profit on fees", at(x, "NetProfitPrf"), at(x, "GrossProfitPrf") - at(x, "ExpensesPrf")),
           ("Without books: total", at(x, "TotBusinessProfession"), at(x, "NetProfit") + at(x, "NetProfitPrf")), ("Speculation", at(p, "NetIncomeFrmSpecActivity"), at(p, "GrossProfit") - at(p, "Expenditure")),
           ("Turnover u/s 44AD", at(ad, "GrsTrnOverOrReceipt"), at(ad, "GrsTrnOverBank") + at(ad, "GrsTotalTrnOverInCash") + at(ad, "GrsTrnOverAnyOthMode")), ("Profit u/s 44AD", at(ad, "TotPersumptiveInc44AD"), at(ad, "PersumptiveInc44AD6Per") + at(ad, "PersumptiveInc44AD8Per")),
           ("Receipts u/s 44ADA", at(ada, "GrsReceipt"), at(ada, "GrsTrnOverBank44ADA") + at(ada, "GrsTotalTrnOverInCash44ADA") + at(ada, "GrsTrnOverAnyOthMode44ADA")), ("Goods vehicles", at(p, "TotalPrsumptvIncUs44E"), added(cars, "PresumptiveIncome"))]
    a = p["TaxProvAppr"]
    return out + [("Profit after tax", a["ProfitAfterTax"], d["PBT"] - at(a, "ProvForCurrTax") - at(a, "ProvDefTax")), ("Profit to share out", a["AmtAvlAppr"], a["ProfitAfterTax"] + at(a, "BalBFPrevYr"))]


def _leaves(x) -> int:
    """Each amount once: a group's own total is left out."""
    if isinstance(x, dict):
        return sum(_leaves(v) for k, v in x.items() if not k.startswith("Tot"))
    return x if isinstance(x, int) else 0


def _balance_sheet(f: dict) -> list:
    s, a = at(f, "PARTA_BS.FundSrc"), at(f, "PARTA_BS.FundApply")
    if not s:
        return []
    c = "CurrAssetLoanAdv"
    return [("Balance sheet", s["TotFundSrc"], a["TotFundApply"]), ("Sources of funds", s["TotFundSrc"], at(s, "PropFund.TotPropFund") + at(s, "LoanFunds.TotLoanFund") + at(s, "DeferredTax") + at(s, "Advances.TotalAdvances")),  # 52, 55
            ("Own funds", at(s, "PropFund.TotPropFund"), at(s, "PropFund.PropCap") + at(s, "PropFund.ResrNSurp.TotResrNSurp")), ("Loans", at(s, "LoanFunds.TotLoanFund"), at(s, "LoanFunds.SecrLoan.TotSecrLoan") + at(s, "LoanFunds.UnsecrLoan.TotUnSecrLoan")),  # 53, 54
            ("Net current assets", at(a, f"{c}.NetCurrAsset"), at(a, f"{c}.TotCurrAssetLoanAdv") - at(a, f"{c}.CurrLiabilitiesProv.TotCurrLiabilitiesProvision")),  # 58
            ("Use of funds", a["TotFundApply"], at(a, "FixedAsset.TotFixedAsset") + at(a, "Investments.TotInvestments") + at(a, f"{c}.NetCurrAsset") + at(a, "MiscAdjust.TotMiscAdjust"))]  # 59


def _head(f: dict, r: dict) -> list:
    b, e, s, p = at(f, BP), at(f, f"{HEAD}.BusSetoffCurrYr"), at(f, f"{HEAD}.SpecBusinessInc"), f[PL]
    presumed = at(p, "PersumptiveInc44AD.TotPersumptiveInc44AD") + at(p, "PersumptiveInc44ADA.TotPersumptiveInc44ADA") + at(p, "TotalPrsumptvIncUs44E")
    away = sum(at(b, f"IncRecCredPLOthHeadDtls.{x}") for x in ("Salary", "HouseProperty", "CapitalGains", "OtherSources", "Us115BBF", "Us115BBG", "115BBH"))
    line_10 = b["BalancePLOthThanSpecBus"] + b["TotExpDebPL"]
    added_back = ("AmtDebPLDisallowUs36", "AmtDebPLDisallowUs37", "AmtDebPLDisallowUs40", "AmtDebPLDisallowUs40A", "AmtDebPLDisallowUs43B", "InterestDisAllowUs23SMEAct", "DeemIncUs41", "DeemIncUs3380HHD80IA", "DeemIncUs43CA", "OthItemDisallowUs28To44DA", "AnyOthIncNotInclInExpDisallowPL")
    before = b["AdjustPLAfterDeprOthSpecInc"] + b["TotAfterAddToPLDeprOthSpecInc"] - b["TotDeductionAmts"]
    head = b["NetPLBusOthThanSpec7A7B7C"]
    left = max(0, s["AdjustedPLFrmSpecuBus"]) - at(e, "SpeculativeInc.BusLossSetoff")
    return [("BP 1: profit in the accounts", b["ProfBfrTaxPL"], at(p, "DebitsToPL.PBT") + presumed + at(p, "NoBooksOfAccPL.TotBusinessProfession") + at(p, "NetIncomeFrmSpecActivity")), ("BP 2a: speculation", at(b, "NetPLFromSpecBus"), at(p, "NetIncomeFrmSpecActivity")),
            ("BP 4a and 35: presumed profit", b["PLUs44sChapXIIG"], presumed), ("BP 35", at(b, "DeemedProfitBusUs.TotDeemedProfitBusUs"), presumed),
            ("BP 6", b["BalancePLOthThanSpecBus"], b["ProfBfrTaxPL"] - at(b, "NetPLFromSpecBus") - away - b["PLUs44sChapXIIG"] - at(b, "IncCredPL.TotExempIncPL")), ("BP 9", b["TotExpDebPL"], sum(at(b, "ExpDebToPLOthHeadDtls").values() if at(b, "ExpDebToPLOthHeadDtls") else ()) + at(b, "ExpDebToPLExemptInc") + at(b, "ExpDebToPLExemptIncDisAllwUs14A")),
            ("BP 10", b["AdjustedPLOthThanSpecBus"], line_10), ("BP 11: depreciation in the accounts", at(b, "DepreciationDebPLCosAct"), at(p, "DebitsToPL.DepreciationAmort")), ("BP 12: depreciation allowed", at(b, "DepreciationAllowITAct32.TotDeprAllowITAct"), at(f, "ScheduleDEP.SummaryFromDeprSch.TotalDepreciation")),
            ("BP 13", b["AdjustPLAfterDeprOthSpecInc"], line_10 + at(b, "DepreciationDebPLCosAct") - at(b, "DepreciationAllowITAct32.TotDeprAllowITAct")), ("BP 26", b["TotAfterAddToPLDeprOthSpecInc"], sum(at(b, k) for k in added_back)),
            ("BP 33", b["TotDeductionAmts"], sum(at(b, k) for k in ("DeductUs32_1_iii", "DebPLUs35ExcessAmt", "AmtDisallUs40NowAllow", "AmtDisallUs43BNowAllow", "AnyOthAmtAllDeduct"))), ("BP 34", b["PLAftAdjDedBusOthThanSpec"], before), ("BP 36", b["NetPLAftAdjBusOthThanSpec"], before + presumed), ("BP 37", head, before + presumed),
            ("BP 42: speculation", s["AdjustedPLFrmSpecuBus"], s["NetPLFrmSpecBus"] + s["AdditionUs28to44DA"] - s["DeductUs28to44DA"]), ("BP D: the head", at(f, f"{HEAD}.IncChrgUnHdProftGain"), head + max(0, s["AdjustedPLFrmSpecuBus"])),
            ("The head against the engine", head + s["AdjustedPLFrmSpecuBus"], r["business"]["income_or_loss"]),
            ("BP E: loss", e["LossSetOffOnBusLoss"], max(0, -head)), ("BP E: set off", e["TotLossSetOffOnBus"], min(max(0, -head), max(0, s["AdjustedPLFrmSpecuBus"]))), ("BP E: loss left", e["LossRemainSetOffOnBus"], e["LossSetOffOnBusLoss"] - e["TotLossSetOffOnBus"]),
            ("Business in CYLA", at(f, "ScheduleCYLA.BusProfExclSpecProf.IncCYLA.IncOfCurYrUnderThatHead"), max(0, head)), ("Speculation in CYLA", at(f, "ScheduleCYLA.SpeculativeInc.IncCYLA.IncOfCurYrUnderThatHead"), left),  # 561, 562
            ("Business in Part B", at(f, "PartB-TI.ProfBusGain.TotProfBusGain"), max(0, head) + left)]  # 914, 922


def _other_information(f: dict) -> list:
    if not f.get(OI):
        return []
    o, b, out = f[OI], at(f, BP), []
    for part, total, line in (("AmtDisallUs36", "TotAmtDisallUs36", "AmtDebPLDisallowUs36"), ("AmtDisallUs37", "TotAmtDisallUs37", "AmtDebPLDisallowUs37"), ("AmtDisallUs40", "TotAmtDisallUs40", "AmtDebPLDisallowUs40"),
                              ("AmtDisallUs40A", "TotAmtDisallUs40A", "AmtDebPLDisallowUs40A"), ("NoCredToPLAmt", "TotNoCredToPLAmt", "AnyOthIncNotInclInExpDisallowPL")):
        out += [(f"Other information, {part}", o[part][total], sum(v for k, v in o[part].items() if isinstance(v, int) and k not in (total, "AmtDisallUs40PyNowAll"))), (f"Other information, {part}, in BP", o[part][total], at(b, line))]
    for part, line in (("AmtDisall43B", "AmtDebPLDisallowUs43B"), ("AmtDisallUs43BPyNowAll", "AmtDisallUs43BNowAllow")):
        x = o[part]["AmtUs43B"]
        out += [(f"Other information, {part}", x["TotAmtUs43b"], sum(v for k, v in x.items() if k != "TotAmtUs43b")), (f"Other information, {part}, in BP", x["TotAmtUs43b"], at(b, line))]
    return out + [("Other information, s.41, in BP", o["ProfTaxAmtUs41"], at(b, "DeemIncUs41")), ("Other information, s.14A, in BP", o["AmountOfExpDisAllwUs14A"], at(b, "ExpDebToPLExemptIncDisAllwUs14A")), ("Other information, earlier s.40, in BP", at(o, "AmtDisallUs40.AmtDisallUs40PyNowAll"), at(b, "AmtDisallUs40NowAllow"))]


def _depreciation(f: dict) -> list:
    out, total = [], 0
    for schedule, part, rate, percent, summary in BLOCKS:
        d, name = at(f, f"{schedule}.{part}.{rate}.DepreciationDetail"), f"{part} at {percent}%"
        have = at(f, f"ScheduleDEP.SummaryFromDeprSch.{summary}")
        total += have
        if not d:
            out.append((f"{name}: no block", have, 0))
            continue
        full, half = max(0, d["WDVFirstDay"] + at(d, "AdditionsGrThan180Days") - d["RealizationTotalPeriod"]), max(0, at(d, "AdditionsLessThan180Days") - at(d, "RealizationPeriodLessThan180days"))
        worn = d["DepreciationAtFullRate"] + sum(at(d, k) for k in ("DepreciationAtHalfRate", "AddlnDeprOnGT180DayAdditions", "AddlnDeprOnLessThan180DayAdditions", "AddlnDeprOnAssetLessThan180Days"))
        out += [(f"{name}: value for the full rate", d["FullRateDeprAmt"], full), (f"{name}: value for half the rate", at(d, "HalfRateDeprAmt"), half), (f"{name}: full rate, a few rupees apart", abs(d["DepreciationAtFullRate"] * 100 - full * percent) > 300, False),
                (f"{name}: half rate, a few rupees apart", abs(at(d, "DepreciationAtHalfRate") * 200 - half * percent) > 600, False), (f"{name}: total", d["TotalDepreciation"], worn), (f"{name}: allowed", d["NetAggregateDepreciation"], worn - d["DepDisAllowUs38_2"]),
                (f"{name}: closing value", d["WDVLastDay"], max(0, full + half - worn)), (f"{name}: in the summary", have, d["NetAggregateDepreciation"])]
    return out + [("Depreciation in all", at(f, "ScheduleDEP.SummaryFromDeprSch.TotalDepreciation"), total)]


def _losses(f: dict) -> list:
    c, b, cfl, ud = f["ScheduleCYLA"], f["ScheduleBFLA"], f.get("ScheduleCFL") or {}, f.get("ITR3ScheduleUD") or {}
    rows, off = [x["IncCYLA"] for x in c.values() if "IncCYLA" in x], at(b, "TotalBFLossSetOff.TotUnabsorbedDeprSetoff")
    loss, late = at(f, f"{HEAD}.BusSetoffCurrYr.LossRemainSetOffOnBus"), at(f, "PartA_GEN1.FilingStatus.ReturnFileSec") == 12
    spec_loss = max(0, -at(f, f"{HEAD}.SpecBusinessInc.AdjustedPLFrmSpecuBus"))
    out = [("Business loss in CYLA", at(c, "TotalCurYr.TotBusLoss"), loss), ("Business loss set off", at(c, "TotalLossSetOff.TotBusLossSetoff"), sum(at(x, "BusLossSetoff") for x in rows)), ("Business loss left", at(c, "LossRemAftSetOff.BalBusLossAftSetoff"), loss - at(c, "TotalLossSetOff.TotBusLossSetoff")),  # 550, 556, 559
           ("Business loss against salary", at(c, "Salary.IncCYLA.BusLossSetoff"), 0), ("Business loss carried forward", at(cfl, "CurrentAYloss.LossSummaryDetail.BusLossOthThanSpecLossCF"), 0 if late else at(c, "LossRemAftSetOff.BalBusLossAftSetoff")),  # 618
           ("Speculation loss carried forward", at(cfl, "CurrentAYloss.LossSummaryDetail.LossFrmSpecBusCF"), 0 if late else spec_loss), ("Earlier depreciation set off", off, sum(at(x, "IncBFLA.BFUnabsorbedDeprSetoff") for x in b.values() if isinstance(x, dict))),  # 589
           ("Earlier depreciation in UD", at(ud, "TotCurYrdepritSetoffInc"), off), ("Earlier depreciation against salary", at(b, "Salary.IncBFLA.BFUnabsorbedDeprSetoff"), 0)]  # 592
    for name, rows_used in (("BusLossOthThanSpecLossCF", ("BusProfExclSpecProf", "SpeculativeInc", "SpecifiedInc")),):  # 585
        kinds = ("BusLossOthThanSpecLossCF", "LossFrmSpecBusCF", "LossFrmSpecifiedBusCF")
        out.append(("Earlier business losses set off", sum(at(cfl, f"AdjTotBFLossInBFLA.LossSummaryDetail.{k}") for k in kinds), sum(at(b, f"{x}.IncBFLA.BFlossPrevYrUndSameHeadSetoff") for x in rows_used)))
    for name in ("BusLossOthThanSpecLossCF", "LossFrmSpecBusCF"):  # 622
        out.append((f"Earlier losses, {name}", at(cfl, f"TotalOfBFLossesEarlierYrs.LossSummaryDetail.{name}"), sum(at(x, f"CarryFwdLossDetail.{name}") for x in cfl.values())))
    out += [("Earlier business loss of a year", at(x, "CarryFwdLossDetail.BusLossOthThanSpecLossCF"), at(x, "CarryFwdLossDetail.BrtFwdBusLoss") - at(x, "CarryFwdLossDetail.AdjustAccTax115BACAmt")) for x in cfl.values()]  # 621
    for x in listed(ud, "ScheduleUD"):  # 625
        out.append((f"Unused depreciation of {x['AssYr']}", x["BalCFNY"], x["AmtBFUD"] - x["AdjustAccTax115BACAmt"] - x["AmtDeprSOCY"]))
    return out


def _firms(f: dict) -> list:
    rows, i, c = listed(f, "ScheduleIF.PartnerFirmDetails"), f.get("ScheduleIF") or {}, at(f, f"{PL}.CreditsToPL.OthIncome")
    return [("Shares of profit", at(i, "TotalProfitShareAmt"), added(rows, "ProfitShareAmt")), ("Interest from firms", at(i, "TotalIntrstAmtDueOrRecv"), at(c, "AmtofInterest")), ("Pay from firms", at(i, "TotalRemunernAmtDueOrRecv"), at(c, "AmtofRem"))]  # 910
