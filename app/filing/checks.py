"""The sums the portal checks when a file is uploaded (reference/cbdt/validation_rules), worked out here from the finished file alone.
They share nothing with the builders, so that a figure put in the wrong place is found before the portal finds it."""
from . import checks_itr2
from .checks_shared import claimed, homes_add_up, schedules_add_up, settled
from .sums import added, at, listed


def wrong_sums(form: str, f: dict, result: dict) -> list[str]:
    """In words, what does not add up. An empty list is a pass."""
    sums = _itr1(f, result) if form == "ITR-1" else checks_itr2.sums(f, result)
    return [f"{words}: the file has {have}, it should be {want}" for words, have, want in sums if abs(have - want) >= (1 if isinstance(want, float) else 0.01)]


def _itr1(f: dict, r: dict) -> list[tuple[str, int, int]]:
    i, t, paid = f["ITR1_IncomeDeductions"], f["ITR1_TaxComputation"], f["TaxPaid"]
    usr, got = i["UsrDeductUndChapVIA"], i["DeductUndChapVIA"]
    homes, tds = listed(i, "PropertyDetails"), "ClaimOutOfTotTDSOnAmtPaid"
    gain = at(f, "LTCG112A.LongCap112A")
    house = at(i, "TotalIncomeChargeableUnHP")
    if f["FilingStatus"]["OptOutNewTaxRegime"] == "N":
        house = max(0, house)  # rule 160: a house loss does not count in the new regime
    out = [
        ("Gross salary", i["GrossSalary"], at(i, "Salary") + at(i, "PerquisitesValue") + at(i, "ProfitsInSalary")),
        ("Exempt allowances", at(i, "AllwncExemptUs10.TotalAllwncExemptUs10"), added(listed(i, "AllwncExemptUs10.AllwncExemptUs10Dtls"), "SalOthAmount")),
        ("Net salary", i["NetSalary"], i["GrossSalary"] - at(i, "AllwncExemptUs10.TotalAllwncExemptUs10")),
        ("Deductions from salary", i["DeductionUs16"], at(i, "DeductionUs16ia") + at(i, "EntertainmentAlw16ii") + at(i, "ProfessionalTaxUs16iii")),
        ("Income from salary", i["IncomeFromSal"], max(0, i["NetSalary"] - i["DeductionUs16"])),
        ("House property", at(i, "TotalIncomeChargeableUnHP"), added(homes, "Rentdetails.IncomeOfHP")),
        ("Other income", i["IncomeOthSrc"], max(0, added(listed(i, "OthersInc.OthersIncDtlsOthSrc"), "OthSrcOthAmount") - at(i, "DeductionUs57iia"))),
        ("Gross total income", i["GrossTotIncome"], i["IncomeFromSal"] + house + i["IncomeOthSrc"]),
        ("Gross total income with the gain on shares", i["GrossTotIncomeIncLTCG112A"], i["GrossTotIncome"] + gain),
        ("Gain on shares", gain, at(f, "LTCG112A.TotSaleCnsdrn") - at(f, "LTCG112A.TotCstAcqisn")),
        ("Total income", i["TotalIncome"], (max(0, i["GrossTotIncomeIncLTCG112A"] - got["TotalChapVIADeductions"]) + 5) // 10 * 10),
        ("Exempt income", at(i, "ExemptIncAgriOthUs10.ExemptIncAgriOthUs10Total"), added(listed(i, "ExemptIncAgriOthUs10.ExemptIncAgriOthUs10Dtls"), "OthAmount")),
        ("Dividends by period", added([x for x in listed(i, "OthersInc.OthersIncDtlsOthSrc") if x["OthSrcNatureDesc"] == "DIV"], "OthSrcOthAmount"), sum(sum(at(x, "DividendInc.DateRange").values()) for x in listed(i, "OthersInc.OthersIncDtlsOthSrc") if x["OthSrcNatureDesc"] == "DIV")),
        ("Tax after rebate", t["TaxPayableOnRebate"], t["TotalTaxPayable"] - t["Rebate87A"]),
        ("Tax with cess", t["GrossTaxLiability"], t["TaxPayableOnRebate"] + t["EducationCess"]),
        ("Tax after relief", t["NetTaxLiability"], t["GrossTaxLiability"] - t["Section89"]),
        ("Interest and fee", t["TotalIntrstPay"], sum(t["IntrstPay"].values())),
        ("Tax, interest and fee", t["TotTaxPlusIntrstPay"], t["NetTaxLiability"] + t["TotalIntrstPay"]),
        ("TDS", paid["TaxesPaid"]["TDS"], added(listed(f, "TDSonSalaries.TDSonSalary"), "TotalTDSSal") + added(listed(f, "TDSonOthThanSals.TDSonOthThanSal"), tds) + added(listed(f, "ScheduleTDS3Dtls.TDS3Details"), "TDSClaimed")),
        ("TCS", paid["TaxesPaid"]["TCS"], added(listed(f, "ScheduleTCS.TCS"), "AmtTCSClaimedThisYear")),
        ("Challans", paid["TaxesPaid"]["AdvanceTax"] + paid["TaxesPaid"]["SelfAssessmentTax"], added(listed(f, "TaxPayments.TaxPayment"), "Amt")),
    ]
    return out + claimed(usr, got, i["GrossTotIncome"]) + homes_add_up(homes) + schedules_add_up(f, usr, got) + settled(paid, t["TotTaxPlusIntrstPay"], f["Refund"]["RefundDue"], r)
