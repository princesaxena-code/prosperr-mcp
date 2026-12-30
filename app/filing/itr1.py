"""ITR-1 in the department's format."""
from prosperr.common import RULES
from prosperr.models import Taxpayer

from . import person, salary, taxes
from .claims import claims
from .dates import quarters
from .exempt import exempt_income
from .house import houses
from .needs import Needs, put
from .portal import Portal

INCOME = "ITR1_IncomeDeductions"
OTHER = "Other income"
PLACES = {"tan": "TDSonOthThanSals.TDSonOthThanSal.EmployerOrDeductorOrCollectDetl.TAN", "name": "TDSonOthThanSals.TDSonOthThanSal.EmployerOrDeductorOrCollectDetl.EmployerOrDeductorOrCollecterName",
          "section": "TDSonOthThanSals.TDSonOthThanSal.TDSSection", "pan": "ScheduleTDS3Dtls.TDS3Details.PANofTenant"}
YEAR = "2025"  # the year in which the tax was deducted


def build(n: Needs, p: Portal, t: Taxpayer, inputs: dict, result: dict, regime: str) -> dict:
    old, r = regime == "old", result
    if t.ltcg_112a:
        gain = {"TotSaleCnsdrn": n.ask("gain.sale", f"Listed shares and equity funds held over a year (gain Rs {t.ltcg_112a}): total sale price", "LTCG112A.TotSaleCnsdrn", group="Gain on shares"), "LongCap112A": t.ltcg_112a}
        gain["TotCstAcqisn"] = None if gain["TotSaleCnsdrn"] is None else gain["TotSaleCnsdrn"] - t.ltcg_112a
        if gain["TotCstAcqisn"] is not None and gain["TotCstAcqisn"] < 0:
            n.case.append("Gain on listed shares: the sale price is less than the gain in the case")
    kinds = {salary.category(n, f"employer.{i}", s.employer_category, "PersonalInfo.EmployerCategory") for i, s in enumerate(t.salaries)}
    if len(kinds - {None}) > 1:
        n.cannot.append("Employers of different kinds: ITR-1 has one place for the kind of employer")
    who = person.personal(n, p, "PersonalInfo", inputs, {"EmployerCategory": next(iter(kinds)) if kinds else "NA"})
    income, schedules = _income(n, p, t, r, old)
    credit = taxes.credits(n, p, t.tds_tcs, PLACES)
    return {
        "CreationInfo": person.creation(n), "Form_ITR1": {"FormName": "ITR-1", "Description": "For individuals being a resident (other than not ordinarily resident)", "AssessmentYear": "2026", "SchemaVer": "Ver1.0", "FormVer": "Ver1.0"},
        "PersonalInfo": who, "FilingStatus": person.filing(n, inputs, regime, r["gross_total_income"]), INCOME: income, "ITR1_TaxComputation": _tax(r), "TaxPaid": _paid(r, credit), "Refund": person.refund(n, p, "Refund", r["refund"], {}),
        **schedules, **_credit_schedules(credit), "TaxPayments": _challans(n, p, inputs), "LTCG112A": gain if t.ltcg_112a else None, "Verification": person.verification(n, p, who["PAN"])}


def _income(n: Needs, p: Portal, t: Taxpayer, r: dict, old: bool) -> tuple[dict, dict]:
    s, employers = r["salary"], salary.employers(n, p, t)

    def total(name: str) -> int | None:
        parts = [getattr(e, name) for e in employers]
        return None if None in parts else sum(parts)
    off = salary.exempt(n, t, s, old, f"{INCOME}.AllwncExemptUs10.AllwncExemptUs10Dtls.SalNatureDesc")
    homes = houses(n, p, t, old, f"{INCOME}.PropertyDetails")
    house = sum(h["Rentdetails"]["IncomeOfHP"] for h in homes)
    if house < -RULES["house_property"]["loss_setoff_cap"]:
        n.cannot.append("A house property loss above Rs 2 lakh needs ITR-2")
    elif old and house + s["income_from_salary"] + r["other_sources"]["income_from_other_sources"] < 0:
        n.cannot.append("A house property loss above the other income has to be carried forward, which needs ITR-2")
    gti = r["gross_total_income"] - r["ltcg_112a_tax_free"]
    deductions, schedules = claims(n, t, r["deductions_chapter_via"], old, "80TTB" in r["deductions_chapter_via"] or _senior(t), INCOME)
    out = {
        "GrossSalary": s["gross_salary"], "Salary": total("salary"), "PerquisitesValue": total("perquisites"), "ProfitsInSalary": total("profits"),
        "AllwncExemptUs10": {"AllwncExemptUs10Dtls": off, "TotalAllwncExemptUs10": s["hra_exemption"] + s["other_exempt_allowances"]},
        "NetSalary": s["gross_salary"] - s["hra_exemption"] - s["other_exempt_allowances"], "DeductionUs16": s["standard_deduction"] + s["entertainment_allowance"] + s["professional_tax"],
        "DeductionUs16ia": s["standard_deduction"], "EntertainmentAlw16ii": s["entertainment_allowance"], "ProfessionalTaxUs16iii": s["professional_tax"], "IncomeFromSal": s["income_from_salary"],
        "PropertyDetails": homes, "TotalIncomeChargeableUnHP": house, "IncomeOthSrc": r["other_sources"]["income_from_other_sources"], "OthersInc": {"OthersIncDtlsOthSrc": _others(n, t)},
        "DeductionUs57iia": r["other_sources"]["family_pension_deduction"], "GrossTotIncome": gti, "GrossTotIncomeIncLTCG112A": r["gross_total_income"], "TotalIncome": r["total_income"],
        "ExemptIncAgriOthUs10": _exempt_income(n, t)}
    schedules["ScheduleEA10_13A"] = salary.rent_table(n, t, s)
    return put(out, deductions), schedules


def _senior(t: Taxpayer) -> bool:
    return t.date_of_birth.isoformat() <= "1966-04-01"  # portal check 13


def _others(n: Needs, t: Taxpayer) -> list[dict]:
    o = t.other_sources
    out = [{"OthSrcNatureDesc": code, "OthSrcOthAmount": amount} for code, amount in (("SAV", o.savings_interest), ("IFD", o.deposit_interest), ("FAP", o.family_pension), ("DIV", o.dividend)) if amount]
    if o.dividend:
        out[-1]["DividendInc"] = {"DateRange": quarters(o.dividend_by_period or [0] * 5)}
    if o.other:
        choices = {k: v for k, v in n.form.place(f"{INCOME}.OthersInc.OthersIncDtlsOthSrc.OthSrcNatureDesc").choices.items() if k not in ("SAV", "IFD", "FAP", "DIV")}
        for key, amount in n.rows("other", f"Other income of Rs {o.other}", o.other, OTHER):
            code = n.ask(f"{key}.kind", "Other income: what is it?", group=OTHER, choices=choices)
            out.append({"OthSrcNatureDesc": code, "OthSrcOthAmount": amount, "OthSrcOthNatOfInc": n.ask(f"{key}.text", "Other income: describe it", group=OTHER) if code == "OTH" else None})
    return out


def _exempt_income(n: Needs, t: Taxpayer) -> dict:
    rows = [{"Category": "AGRI", "OthAmount": t.agricultural_income}] if t.agricultural_income else []
    rows += exempt_income(n, f"{INCOME}.ExemptIncAgriOthUs10.ExemptIncAgriOthUs10Dtls")
    return {"ExemptIncAgriOthUs10Dtls": rows, "ExemptIncAgriOthUs10Total": sum(x["OthAmount"] or 0 for x in rows)}


def _tax(r: dict) -> dict:
    interest = {"IntrstPayUs234A": r["interest_234A"], "IntrstPayUs234B": r["interest_234B"], "IntrstPayUs234C": r["interest_234C"], "LateFilingFee234F": r["fee_234F"]}
    return {"TotalTaxPayable": r["tax_at_slab_rates"], "Rebate87A": r["rebate_87A"], "TaxPayableOnRebate": r["tax_after_rebate"], "EducationCess": r["cess"], "GrossTaxLiability": r["tax_after_rebate"] + r["cess"],
            "Section89": r["relief_89"], "NetTaxLiability": r["net_tax"], "TotalIntrstPay": sum(interest.values()), "IntrstPay": interest, "TotTaxPlusIntrstPay": r["total_liability"]}


def _paid(r: dict, credit: taxes.Credits) -> dict:
    parts = {"AdvanceTax": r["advance_tax"], "TDS": credit.tds, "TCS": credit.collected, "SelfAssessmentTax": r["self_assessment_tax"]}
    return {"TaxesPaid": {**parts, "TotalTaxesPaid": sum(parts.values())}, "BalTaxPayable": r["tax_payable"]}


def _who(x: dict) -> dict:
    return {"EmployerOrDeductorOrCollectDetl": {"TAN": x["tan"], "EmployerOrDeductorOrCollecterName": x["name"]}}


def _credit_schedules(c: taxes.Credits) -> dict:
    return {
        "TDSonSalaries": {"TDSonSalary": [{**_who(x), "IncChrgSal": x["income"], "TotalTDSSal": x["tax"]} for x in c.salary], "TotalTDSonSalaries": sum(x["tax"] for x in c.salary)} if c.salary else None,
        "TDSonOthThanSals": {"TDSonOthThanSal": [{**_who(x), "TDSSection": x["section"], "AmtForTaxDeduct": x["gross"], "DeductedYr": YEAR, "TotTDSOnAmtPaid": x["tax"], "ClaimOutOfTotTDSOnAmtPaid": x["tax"]} for x in c.other],
                             "TotalTDSonOthThanSals": sum(x["tax"] for x in c.other)} if c.other else None,
        "ScheduleTDS3Dtls": {"TDS3Details": [{"PANofTenant": x["pan"], "TDSSection": x["section"], "NameOfTenant": x["name"], "GrsRcptToTaxDeduct": x["gross"], "DeductedYr": YEAR, "TDSDeducted": x["tax"], "TDSClaimed": x["tax"]} for x in c.buyer],
                             "TotalTDS3Details": sum(x["tax"] for x in c.buyer)} if c.buyer else None,
        "ScheduleTCS": {"TCS": [{**_who(x), "AmtTaxCollected": x["tax"], "CollectedYr": YEAR, "TotalTCS": x["tax"], "AmtTCSClaimedThisYear": x["tax"]} for x in c.tcs], "TotalSchTCS": c.collected} if c.tcs else None}


def _challans(n: Needs, p: Portal, inputs: dict) -> dict | None:
    rows = taxes.challans(n, p, inputs, "TaxPayments.TaxPayment")
    return {"TaxPayment": rows, "TotalTaxPayments": sum(x["Amt"] for x in rows)} if rows else None
