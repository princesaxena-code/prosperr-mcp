"""ITR-1 in the department's format."""
from prosperr.models import Taxpayer

from . import person, small, taxes
from .exempt import exempt_income
from .needs import Needs
from .portal import Portal

INCOME = "ITR1_IncomeDeductions"
PLACES = {"tan": "TDSonOthThanSals.TDSonOthThanSal.EmployerOrDeductorOrCollectDetl.TAN", "name": "TDSonOthThanSals.TDSonOthThanSal.EmployerOrDeductorOrCollectDetl.EmployerOrDeductorOrCollecterName",
          "section": "TDSonOthThanSals.TDSonOthThanSal.TDSSection", "pan": "ScheduleTDS3Dtls.TDS3Details.PANofTenant"}


def build(n: Needs, p: Portal, t: Taxpayer, inputs: dict, result: dict, regime: str) -> dict:
    r = result
    gain, kind = small.gain_on_shares(n, t), small.employer_kind(n, t)
    who = person.personal(n, p, "PersonalInfo", inputs, {"EmployerCategory": kind})
    income, schedules = small.income(n, p, t, r, regime == "old", INCOME, "EntertainmentAlw16ii")
    income["ExemptIncAgriOthUs10"] = _exempt_income(n, t)
    credit = taxes.credits(n, p, t.tds_tcs, PLACES)
    tax = small.tax(r)
    return {
        "CreationInfo": person.creation(), "Form_ITR1": {"FormName": "ITR-1", "Description": "For individuals being a resident (other than not ordinarily resident)", "AssessmentYear": "2026", "SchemaVer": "Ver1.0", "FormVer": "Ver1.0"},
        "PersonalInfo": who, "FilingStatus": person.filing(n, inputs, regime, r["gross_total_income"]), INCOME: income, "ITR1_TaxComputation": {**tax, "TotalIntrstPay": sum(tax["IntrstPay"].values())}, "TaxPaid": small.paid(r, credit),
        "Refund": person.refund(n, p, "Refund", r["refund"], {}), **schedules, **_credit_schedules(credit), "TaxPayments": small.challans(n, p, inputs, "TaxPayments"), "LTCG112A": gain, "Verification": person.verification(n, p, who["PAN"])}


def _exempt_income(n: Needs, t: Taxpayer) -> dict:
    rows = [{"Category": "AGRI", "OthAmount": t.agricultural_income}] if t.agricultural_income else []
    rows += exempt_income(n, f"{INCOME}.ExemptIncAgriOthUs10.ExemptIncAgriOthUs10Dtls")
    return {"ExemptIncAgriOthUs10Dtls": rows, "ExemptIncAgriOthUs10Total": sum(x["OthAmount"] or 0 for x in rows)}


def _credit_schedules(c: taxes.Credits) -> dict:
    return {
        "TDSonSalaries": small.salary_tds(c),
        "TDSonOthThanSals": {"TDSonOthThanSal": [{**small.deductor(x), "TDSSection": x["section"], "AmtForTaxDeduct": x["gross"], "DeductedYr": small.YEAR, "TotTDSOnAmtPaid": x["tax"], "ClaimOutOfTotTDSOnAmtPaid": x["tax"]} for x in c.other],
                             "TotalTDSonOthThanSals": sum(x["tax"] for x in c.other)} if c.other else None,
        "ScheduleTDS3Dtls": {"TDS3Details": [{"PANofTenant": x["pan"], "TDSSection": x["section"], "NameOfTenant": x["name"], "GrsRcptToTaxDeduct": x["gross"], "DeductedYr": small.YEAR, "TDSDeducted": x["tax"], "TDSClaimed": x["tax"]} for x in c.buyer],
                             "TotalTDS3Details": sum(x["tax"] for x in c.buyer)} if c.buyer else None,
        "ScheduleTCS": {"TCS": [{**small.deductor(x), "AmtTaxCollected": x["tax"], "CollectedYr": small.YEAR, "TotalTCS": x["tax"], "AmtTCSClaimedThisYear": x["tax"]} for x in c.tcs], "TotalSchTCS": c.collected} if c.tcs else None}
