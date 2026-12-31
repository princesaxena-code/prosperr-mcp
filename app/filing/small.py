"""What ITR-1 and ITR-4 share: salary, houses, other income, deductions, tax and what was paid."""
from prosperr.common import RULES
from prosperr.models import Taxpayer

from . import salary, taxes
from .claims import claims
from .dates import quarters
from .house import houses
from .needs import Needs, put
from .portal import Portal

OTHER = "Other income"
YEAR = "2025"  # the year in which the tax was deducted


def gain_on_shares(n: Needs, t: Taxpayer) -> dict | None:
    """The tax-free gain u/s 112A, with its sale price."""
    if not t.ltcg_112a:
        return None
    price = n.ask("gain.sale", f"Listed shares and equity funds held over a year (gain Rs {t.ltcg_112a}): total sale price", "LTCG112A.TotSaleCnsdrn", group="Gain on shares")
    if price is not None and price < t.ltcg_112a:
        n.case.append("Gain on listed shares: the sale price is less than the gain in the case")
    return {"TotSaleCnsdrn": price, "LongCap112A": t.ltcg_112a, "TotCstAcqisn": None if price is None else price - t.ltcg_112a}


def employer_kind(n: Needs, t: Taxpayer) -> str:
    kinds = {salary.category(n, f"employer.{i}", s.employer_category, "PersonalInfo.EmployerCategory") for i, s in enumerate(t.salaries)}
    if len(kinds - {None}) > 1:
        n.cannot.append(f"Employers of different kinds: {n.form.root[:3]}-{n.form.root[3:]} has one place for the kind of employer")
    return next(iter(kinds)) if kinds else "NA"


def income(n: Needs, p: Portal, t: Taxpayer, r: dict, old: bool, at: str, entertainment: str) -> tuple[dict, dict]:
    """(the page of income at `at`, the schedules of its deductions). `entertainment` is the one name that the two forms write differently."""
    larger = "ITR-2" if n.form.root == "ITR1" else "ITR-3"
    business = r.get("business", {}).get("income_from_business", 0)
    s, employers = r["salary"], salary.employers(n, p, t)

    def total(name: str) -> int | None:
        parts = [getattr(e, name) for e in employers]
        return None if None in parts else sum(parts)
    off = salary.exempt(n, t, s, old, f"{at}.AllwncExemptUs10.AllwncExemptUs10Dtls.SalNatureDesc")
    homes = houses(n, p, t, old, f"{at}.PropertyDetails")
    house = sum(h["Rentdetails"]["IncomeOfHP"] for h in homes)
    if house < -RULES["house_property"]["loss_setoff_cap"]:
        n.cannot.append(f"A house property loss above Rs 2 lakh needs {larger}")
    elif old and house + s["income_from_salary"] + business + r["other_sources"]["income_from_other_sources"] < 0:
        n.cannot.append(f"A house property loss above the other income has to be carried forward, which needs {larger}")
    gti = r["gross_total_income"] - r["ltcg_112a_tax_free"]
    deductions, schedules = claims(n, t, r["deductions_chapter_via"], old, "80TTB" in r["deductions_chapter_via"] or _senior(t), at, gti)
    out = {
        "GrossSalary": s["gross_salary"], "Salary": total("salary"), "PerquisitesValue": total("perquisites"), "ProfitsInSalary": total("profits"),
        "AllwncExemptUs10": {"AllwncExemptUs10Dtls": off, "TotalAllwncExemptUs10": s["hra_exemption"] + s["other_exempt_allowances"]},
        "NetSalary": s["gross_salary"] - s["hra_exemption"] - s["other_exempt_allowances"], "DeductionUs16": s["standard_deduction"] + s["entertainment_allowance"] + s["professional_tax"],
        "DeductionUs16ia": s["standard_deduction"], entertainment: s["entertainment_allowance"], "ProfessionalTaxUs16iii": s["professional_tax"], "IncomeFromSal": s["income_from_salary"],
        "PropertyDetails": homes, "TotalIncomeChargeableUnHP": house, "IncomeOthSrc": r["other_sources"]["income_from_other_sources"], "OthersInc": {"OthersIncDtlsOthSrc": _others(n, t, at)},
        "DeductionUs57iia": r["other_sources"]["family_pension_deduction"], "GrossTotIncome": gti, "GrossTotIncomeIncLTCG112A": r["gross_total_income"], "TotalIncome": r["total_income"]}
    schedules["ScheduleEA10_13A"] = salary.rent_table(n, t, s)
    return put(out, deductions), schedules


def _senior(t: Taxpayer) -> bool:
    return t.date_of_birth.isoformat() <= "1966-04-01"  # portal check 13


def _others(n: Needs, t: Taxpayer, at: str) -> list[dict]:
    o = t.other_sources
    out = [{"OthSrcNatureDesc": code, "OthSrcOthAmount": amount} for code, amount in (("SAV", o.savings_interest), ("IFD", o.deposit_interest), ("FAP", o.family_pension), ("DIV", o.dividend)) if amount]
    if o.dividend:
        out[-1]["DividendInc"] = {"DateRange": quarters(o.dividend_by_period or [0] * 5)}
    if o.other:
        choices = {k: v for k, v in n.form.place(f"{at}.OthersInc.OthersIncDtlsOthSrc.OthSrcNatureDesc").choices.items() if k not in ("SAV", "IFD", "FAP", "DIV")}
        for key, amount in n.rows("other", f"Other income of Rs {o.other}", o.other, OTHER):
            code = n.ask(f"{key}.kind", "Other income: what is it?", group=OTHER, choices=choices)
            out.append({"OthSrcNatureDesc": code, "OthSrcOthAmount": amount, "OthSrcOthNatOfInc": n.ask(f"{key}.text", "Other income: describe it", group=OTHER) if code == "OTH" else None})
    return out


def tax(r: dict) -> dict:
    interest = {"IntrstPayUs234A": r["interest_234A"], "IntrstPayUs234B": r["interest_234B"], "IntrstPayUs234C": r["interest_234C"], "LateFilingFee234F": r["fee_234F"]}
    return {"TotalTaxPayable": r["tax_at_slab_rates"], "Rebate87A": r["rebate_87A"], "TaxPayableOnRebate": r["tax_after_rebate"], "EducationCess": r["cess"], "GrossTaxLiability": r["tax_after_rebate"] + r["cess"],
            "Section89": r["relief_89"], "NetTaxLiability": r["net_tax"], "IntrstPay": interest, "TotTaxPlusIntrstPay": r["total_liability"]}


def paid(r: dict, credit: taxes.Credits) -> dict:
    parts = {"AdvanceTax": r["advance_tax"], "TDS": credit.tds, "TCS": credit.collected, "SelfAssessmentTax": r["self_assessment_tax"]}
    return {"TaxesPaid": {**parts, "TotalTaxesPaid": sum(parts.values())}, "BalTaxPayable": r["tax_payable"]}


def deductor(x: dict) -> dict:
    return {"EmployerOrDeductorOrCollectDetl": {"TAN": x["tan"], "EmployerOrDeductorOrCollecterName": x["name"]}}


def salary_tds(c: taxes.Credits) -> dict | None:
    return {"TDSonSalary": [{**deductor(x), "IncChrgSal": x["income"], "TotalTDSSal": x["tax"]} for x in c.salary], "TotalTDSonSalaries": sum(x["tax"] for x in c.salary)} if c.salary else None


def challans(n: Needs, p: Portal, inputs: dict, schedule: str) -> dict | None:
    rows = taxes.challans(n, p, inputs, f"{schedule}.TaxPayment")
    return {"TaxPayment": rows, "TotalTaxPayments": sum(x["Amt"] for x in rows)} if rows else None
