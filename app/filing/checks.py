"""The sums the portal checks when a file is uploaded (reference/cbdt/validation_rules), worked out here from the finished file alone.
They share nothing with the builders, so that a figure put in the wrong place is found before the portal finds it."""
from . import checks_itr2, checks_itr3
from .checks_shared import claimed, homes_add_up, schedules_add_up, settled
from .sums import added, at, listed


def wrong_sums(form: str, f: dict, result: dict) -> list[str]:
    """In words, what does not add up. An empty list is a pass."""
    sums = SUMS[form](f, result)
    return [f"{words}: the file has {have}, it should be {want}" for words, have, want in sums if abs(have - want) >= (1 if isinstance(want, float) else 0.01)]


def _itr1(f: dict, r: dict) -> list[tuple[str, int, int]]:
    i, t = f["ITR1_IncomeDeductions"], f["ITR1_TaxComputation"]
    return _small(f, r, i, t, f["FilingStatus"]["OptOutNewTaxRegime"] == "N", "EntertainmentAlw16ii") + [
        ("Exempt income", at(i, "ExemptIncAgriOthUs10.ExemptIncAgriOthUs10Total"), added(listed(i, "ExemptIncAgriOthUs10.ExemptIncAgriOthUs10Dtls"), "OthAmount")),
        ("Interest and fee", t["TotalIntrstPay"], sum(t["IntrstPay"].values())),
        ("TDS other than on salary", at(f, "TDSonOthThanSals.TotalTDSonOthThanSals"), added(listed(f, "TDSonOthThanSals.TDSonOthThanSal"), "ClaimOutOfTotTDSOnAmtPaid")),
        ("Challans", at(f, "TaxPayments.TotalTaxPayments"), added(listed(f, "TaxPayments.TaxPayment"), "Amt"))]


def _itr4(f: dict, r: dict) -> list[tuple[str, int, int]]:
    i, t, b, s = f["IncomeDeductions"], f["TaxComputation"], f["ScheduleBP"], f["FilingStatus"]
    new = "Y" in (s.get("F10IEAEarlierAYNewRegime"), s.get("F10IEACurrAYNewRegime")) or s.get("F10IEACurrAYOldRegime") == "N"  # as the utility tells it
    ad, ada, ae, books, cars = at(b, "PersumptiveInc44AD") or {}, at(b, "PersumptiveInc44ADA") or {}, b["PersumptiveInc44AE"], b["FinanclPartclrOfBusiness"], listed(b, "GoodsDtlsUs44AE")
    return _small(f, r, i, t, new, "EntertainmntalwncUs16ii") + [
        ("Business income", i["IncomeFromBusinessProf"], ae["IncChargeableUnderBus"]),  # rule 2
        ("Business income by section", ae["IncChargeableUnderBus"], at(ad, "TotPersumptiveInc44AD") + at(ada, "TotPersumptiveInc44ADA") + ae["TotalPersumptiveInc"]),
        ("Turnover u/s 44AD", at(ad, "GrsTotalTrnOver"), at(ad, "GrsTrnOverBank") + at(ad, "GrsTotalTrnOverInCash") + at(ad, "GrsTrnOverAnyOthMode")),  # 240
        ("Profit u/s 44AD", at(ad, "TotPersumptiveInc44AD"), at(ad, "PersumptiveInc44AD6Per") + at(ad, "PersumptiveInc44AD8Per")),  # 7
        ("Profit u/s 44AD below 6% or 8%", (at(ad, "PersumptiveInc44AD6Per") + 1) * 100 < at(ad, "GrsTrnOverBank") * 6 or (at(ad, "PersumptiveInc44AD8Per") + 1) * 100 < (at(ad, "GrsTotalTrnOver") - at(ad, "GrsTrnOverBank")) * 8, False),  # 5, 6
        ("Receipts u/s 44ADA", at(ada, "GrsReceipt"), at(ada, "GrsTrnOverBank44ADA") + at(ada, "GrsTotalTrnOverInCash44ADA") + at(ada, "GrsTrnOverAnyOthMode44ADA")),  # 239
        ("Profit u/s 44ADA below half", (at(ada, "TotPersumptiveInc44ADA") + 1) * 2 < at(ada, "GrsReceipt"), False),  # 14
        ("Goods vehicles", ae["TotPersumInc44AE"], added(cars, "PresumptiveIncome")),  # 136
        ("Goods vehicles below the least income", sum(x["PresumptiveIncome"] < x["HoldingPeriod"] * (1000 * x["TonnageCapacity"] if x["TonnageCapacity"] > 12 else 7500) for x in cars), 0),  # 144
        ("Capital and liabilities", books["TotCapLiabilities"], sum(at(books, x) for x in ("PartnerMemberOwnCapital", "SecuredLoans", "UnSecuredLoans", "Advances", "SundryCreditors", "OthrCurrLiab"))),  # 3
        ("Assets", books["TotalAssets"], sum(at(books, x) for x in ("FixedAssets", "Investments", "Inventories", "SundryDebtors", "BalWithBanks", "CashInHand", "LoansAndAdvances", "OtherAssets"))),  # 4
        ("Turnover for GST", at(b, "TotalTurnoverGrsRcptGSTIN"), added(listed(b, "TurnoverGrsRcptForGSTIN"), "AmtTurnGrossRcptGSTIN")),
        ("Exempt income", at(f, "TaxExmpIntIncDtls.OthersInc.OthersTotalTaxExe"), added(listed(f, "TaxExmpIntIncDtls.OthersInc.OthersIncDtls"), "OthAmount")),
        ("TDS other than on salary", at(f, "TDSonOthThanSals.TotalTDSonOthThanSals"), added(listed(f, "TDSonOthThanSals.TDSonOthThanSalDtls"), "TDSClaimed")),  # 119
        ("Challans", at(f, "ScheduleIT.TotalTaxPayments"), added(listed(f, "ScheduleIT.TaxPayment"), "Amt"))]  # 110


def _small(f: dict, r: dict, i: dict, t: dict, new: bool, entertainment: str) -> list[tuple[str, int, int]]:
    """What ITR-1 and ITR-4 share."""
    paid, usr, got = f["TaxPaid"], i["UsrDeductUndChapVIA"], i["DeductUndChapVIA"]
    homes, gain, business = listed(i, "PropertyDetails"), at(f, "LTCG112A.LongCap112A"), at(i, "IncomeFromBusinessProf")
    house = at(i, "TotalIncomeChargeableUnHP")
    if new:
        house = max(0, house)  # ITR-1 rule 160: a house loss does not count in the new regime
    out = [
        ("Gross salary", i["GrossSalary"], at(i, "Salary") + at(i, "PerquisitesValue") + at(i, "ProfitsInSalary")),
        ("Exempt allowances", at(i, "AllwncExemptUs10.TotalAllwncExemptUs10"), added(listed(i, "AllwncExemptUs10.AllwncExemptUs10Dtls"), "SalOthAmount")),
        ("Net salary", i["NetSalary"], i["GrossSalary"] - at(i, "AllwncExemptUs10.TotalAllwncExemptUs10")),
        ("Deductions from salary", i["DeductionUs16"], at(i, "DeductionUs16ia") + at(i, entertainment) + at(i, "ProfessionalTaxUs16iii")),
        ("Income from salary", i["IncomeFromSal"], max(0, i["NetSalary"] - i["DeductionUs16"])),
        ("House property", at(i, "TotalIncomeChargeableUnHP"), added(homes, "Rentdetails.IncomeOfHP")),
        ("Other income", i["IncomeOthSrc"], max(0, added(listed(i, "OthersInc.OthersIncDtlsOthSrc"), "OthSrcOthAmount") - at(i, "DeductionUs57iia"))),
        ("Gross total income", i["GrossTotIncome"], i["IncomeFromSal"] + business + house + i["IncomeOthSrc"]),
        ("Gross total income with the gain on shares", i["GrossTotIncomeIncLTCG112A"], i["GrossTotIncome"] + gain),
        ("Gain on shares", gain, at(f, "LTCG112A.TotSaleCnsdrn") - at(f, "LTCG112A.TotCstAcqisn")),
        ("Total income", i["TotalIncome"], (max(0, i["GrossTotIncomeIncLTCG112A"] - got["TotalChapVIADeductions"]) + 5) // 10 * 10),
        ("Dividends by period", added([x for x in listed(i, "OthersInc.OthersIncDtlsOthSrc") if x["OthSrcNatureDesc"] == "DIV"], "OthSrcOthAmount"), sum(sum(at(x, "DividendInc.DateRange").values()) for x in listed(i, "OthersInc.OthersIncDtlsOthSrc") if x["OthSrcNatureDesc"] == "DIV")),
        ("Tax after rebate", t["TaxPayableOnRebate"], t["TotalTaxPayable"] - t["Rebate87A"]),
        ("Tax with cess", t["GrossTaxLiability"], t["TaxPayableOnRebate"] + t["EducationCess"]),
        ("Tax after relief", t["NetTaxLiability"], t["GrossTaxLiability"] - t["Section89"]),
        ("Tax, interest and fee", t["TotTaxPlusIntrstPay"], t["NetTaxLiability"] + sum(t["IntrstPay"].values())),
        ("TDS", paid["TaxesPaid"]["TDS"], added(listed(f, "TDSonSalaries.TDSonSalary"), "TotalTDSSal") + at(f, "TDSonOthThanSals.TotalTDSonOthThanSals") + added(listed(f, "ScheduleTDS3Dtls.TDS3Details"), "TDSClaimed")),
        ("TCS", paid["TaxesPaid"]["TCS"], added(listed(f, "ScheduleTCS.TCS"), "AmtTCSClaimedThisYear")),
        ("Advance and self-assessment tax", paid["TaxesPaid"]["AdvanceTax"] + paid["TaxesPaid"]["SelfAssessmentTax"], at(f, "TaxPayments.TotalTaxPayments") or at(f, "ScheduleIT.TotalTaxPayments")),
    ]
    return out + claimed(usr, got, i["GrossTotIncome"]) + homes_add_up(homes) + schedules_add_up(f, usr, got) + settled(paid, t["TotTaxPlusIntrstPay"], f["Refund"]["RefundDue"], r)


SUMS = {"ITR-1": _itr1, "ITR-2": checks_itr2.sums, "ITR-3": checks_itr3.sums, "ITR-4": _itr4}
