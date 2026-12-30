"""Runs the formulas of the department's offline utility on our taxpayers, and types what its interest formulas need."""
import json
import subprocess
from pathlib import Path

FORMULAS = Path(__file__).parent.parent.parent / "reference/cbdt/utilities/offline_1.2.5"
LINES = ("234F", "234C", "234B", "234A")
INTEREST = {form: [start + name for name in ("LateFilingFee234F", "IntrstPayUs234C", "IntrstPayUs234B", "IntrstPayUs234A")] for form, start in
            (("itr1", "Total_Tax_Liability.Total_Int_fee."), ("itr2", "PartB_TTI.ComputationOfTaxLiability.IntrstPay."),
             ("itr3", "PartB_TTI.ComputationOfTaxLiability.IntrstPay."), ("itr4", "Total_Tax_Liability.Computatin_of_Tax."))}
PERIODS = ("Upto15Of6", "Upto15Of9", "Up16Of9To15Of12", "Up16Of12To15Of3", "Up16Of3To31Of3")


def _common(t, r) -> tuple[list, str, int, str]:
    """(challans, whether the old regime is chosen, section of filing, whether only the seventh proviso requires the return)"""
    challans = [{"DateDep": str(p.paid_on), "Amt": p.amount} for p in [*t.advance_tax, *t.self_assessment_tax]]
    must = t.tds_tcs >= (50000 if t.date_of_birth.year < 1966 else 25000)
    return challans, "Y" if r["regime"] == "old" else "N", 11 if str(t.filing_date) <= "2026-07-31" else 12, "Y" if must else "N"


def itr1(t, r) -> dict:
    challans, old, section, must = _common(t, r)
    person, paid, tax = "Personal_Information.", "TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.", "Total_Tax_Liability."
    income = "Gross_Total_Income.ITR1_IncomeDeductions."
    data = {person + "Profile.DOB": str(t.date_of_birth), person + "FilingStatus.OptOutNewTaxRegime": old, person + "FilingStatus.ReturnFileSec": section,
            person + "FilingStatus.SeventhProvisio139": must, "Tax_Paid.TaxPayments.TaxPayment": challans,
            paid + "AdvanceTax": r["advance_tax"], paid + "TDS1_Extra1": t.tds_tcs, paid + "TDS_Unused1": t.tds_tcs,
            income + "Group.GrossTotIncomeIncLTCG112A": r["gross_total_income"], tax + "Computatin_of_Tax.NetTaxLiability": r["net_tax"],
            tax + "Computatin_of_Tax.Rebate87A": r["rebate_87A"], tax + "Computation_of_Income.TotalIncome": r["total_income"]}
    if t.other_sources.dividend:
        dates = {"DateRange": dict(zip(PERIODS, t.other_sources.dividend_by_period))}
        data[income + "Income_From_OS.OthersIncDtlsOthSrc"] = [{"OthSrcNatureDesc": "DIV", "OthSrcOthAmount": t.other_sources.dividend, "DividendInc": dates}]
    return {"form": "itr1", "filed": str(t.filing_date), "data": data}


def itr2(t, r, short_term: list, long_term: list) -> dict:
    """`short_term` and `long_term` are gains taxed at 20% and 12.5% (not on listed shares) in each period."""
    challans, old, section, must = _common(t, r)
    general, tax, paid = "PartA_GEN1.", "PartB_TTI.ComputationOfTaxLiability.", "PartB_TTI.TaxPaid.TaxesPaid."
    special = sum(short_term) + sum(long_term)
    data = {general + "PersonalInfo.DOB": str(t.date_of_birth), general + "PersonalInfo.Status": "I", general + "FilingStatus.ResidentialStatus": "RES",
            general + "FilingStatus.OptOutNewTaxRegime": old, general + "FilingStatus.ReturnFileSec": section, general + "FilingStatus.SeventhProvisio139": must,
            "PartB_TI.AggregateIncome": r["total_income"] - special, "PartB_TI.TotalIncome": r["total_income"], "PartB_TI.GrossTotalIncome": r["gross_total_income"],
            tax + "NetTaxLiability": r["net_tax"], tax + "Rebate87A": r["rebate_87A"], tax + "TaxPayableOnRebate": r["tax_after_rebate"],
            tax + "TotalSurcharge": r["surcharge"], paid + "TDS": t.tds_tcs, paid + "AdvanceTax": r["advance_tax"], "ScheduleIT.TaxPayment": challans,
            "ScheduleSI.TotSplRateInc": special, "ScheduleSI.TotSplRateIncTax": sum(x["tax"] for x in r["tax_at_special_rates"].values())}
    gains = "ScheduleCGFor23.AccruOrRecOfCG."
    for name, parts in ((gains + "ShortTermUnder20Per", short_term), (gains + "LongTermUnder12_5Per", long_term),
                        ("ScheduleOS.DividendIncUs115BBDA", t.other_sources.dividend_by_period or [0] * 5)):
        data |= {f"{name}.DateRange.{period}": amount for period, amount in zip(PERIODS, parts)}
    return {"form": "itr2", "filed": str(t.filing_date), "data": data}


def run(cases: list) -> list[dict]:
    """offline.js explains a case. Each result is {field: value} for the fields in its `want`."""
    done = subprocess.run(["node", str(Path(__file__).with_name("offline.js")), str(FORMULAS)], input=json.dumps(cases), capture_output=True, text=True, check=True)
    return json.loads(done.stdout)


def interest(cases: list) -> list[dict]:
    """{"234F": , "234C": , "234B": , "234A": } for each case of itr1() or itr2(), or an interest_case() of the other forms."""
    fields = [INTEREST[case["form"]] for case in cases]
    results = run([case | {"want": f, "only": f} for case, f in zip(cases, fields)])
    return [{line: u[field] for line, field in zip(LINES, f)} for u, f in zip(results, fields)]
