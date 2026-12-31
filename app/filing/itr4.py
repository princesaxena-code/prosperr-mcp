"""ITR-4 in the department's format."""
from prosperr.itr4_models import Itr4Taxpayer

from . import person, small, taxes
from .exempt import exempt_income
from .needs import Needs
from .portal import Portal
from .presumptive import GROUP, codes, fees, turnover, vehicles
from .regime_form import large_receipts, option

INCOME = "IncomeDeductions"
PLACES = {"tan": "TDSonOthThanSals.TDSonOthThanSalDtls.TANOfDeductor", "name": "TDSonSalaries.TDSonSalary.EmployerOrDeductorOrCollectDetl.EmployerOrDeductorOrCollecterName",
          "section": "TDSonOthThanSals.TDSonOthThanSalDtls.TDSSection", "pan": "ScheduleTDS3Dtls.TDS3Details.PANofTenant", "head": "TDSonOthThanSals.TDSonOthThanSalDtls.HeadOfIncome"}
BOOKS = {  # the financial particulars: (place, words, whether the portal insists on it, by its rule 139)
    "TotCapLiabilities": (("PartnerMemberOwnCapital", "own capital", False), ("SecuredLoans", "secured loans", False), ("UnSecuredLoans", "unsecured loans", False), ("Advances", "advances received", False),
                          ("SundryCreditors", "owed to suppliers (sundry creditors)", True), ("OthrCurrLiab", "other liabilities", False)),
    "TotalAssets": (("FixedAssets", "fixed assets", False), ("Investments", "investments", False), ("Inventories", "stock (inventories)", True), ("SundryDebtors", "owed by customers (sundry debtors)", True),
                    ("BalWithBanks", "balance with banks", False), ("CashInHand", "cash in hand", True), ("LoansAndAdvances", "loans and advances given", False), ("OtherAssets", "other assets", False))}


def build(n: Needs, p: Portal, t: Itr4Taxpayer, inputs: dict, r: dict, regime: str) -> dict:
    if t.status != "individual":
        n.cannot.append("Hindu undivided families and firms")
    who = person.personal(n, p, "PersonalInfo", inputs, {"EmployerCategory": small.employer_kind(n, t), "Status": "I"})
    income, schedules = small.income(n, p, t, r, regime == "old", INCOME, "EntertainmntalwncUs16ii")
    credit, given = taxes.credits(n, p, t.tds_tcs, PLACES), t.presumptive
    receipts = large_receipts(sum(b.turnover for b in given.businesses), sum(x.receipts for x in given.professions))
    status = person.filing(n, inputs, regime, r["gross_total_income"], {"due": r["due_date"], "receipts": receipts, "regime": option(n, t.regime_option, regime, r["due_date"], "FilingStatus")})
    return {
        "CreationInfo": person.creation(), "Form_ITR4": {"FormName": "ITR-4", "Description": "For presumptive income from business and profession", "AssessmentYear": "2026", "SchemaVer": "Ver1.0", "FormVer": "Ver1.0"},
        "PersonalInfo": who, "FilingStatus": status, INCOME: {"IncomeFromBusinessProf": r["business"]["income_from_business"], **income}, "TaxComputation": small.tax(r), "TaxPaid": small.paid(r, credit),
        "Refund": person.refund(n, p, "Refund", r["refund"], {}), **schedules, "ScheduleBP": _business(n, t, r), "TaxExmpIntIncDtls": _exempt(n, t), **_credit_schedules(credit),
        "ScheduleIT": small.challans(n, p, inputs, "ScheduleIT"), "LTCG112A": small.gain_on_shares(n, t), "Verification": person.verification(n, p, who["PAN"])}


def _business(n: Needs, t: Itr4Taxpayer, r: dict) -> dict:
    p, out = t.presumptive, {}
    if sold := turnover(n, p):
        out |= {"NatOfBus44AD": codes(n, p.businesses, "ad", "Business", "ScheduleBP.NatOfBus44AD", "CodeAD"),
                "PersumptiveInc44AD": {"GrsTotalTrnOver": sold.total, "GrsTrnOverBank": sold.bank, "GrsTotalTrnOverInCash": sold.cash, "GrsTrnOverAnyOthMode": sold.other,
                                       "PersumptiveInc44AD6Per": sold.at_6, "PersumptiveInc44AD8Per": sold.at_8, "TotPersumptiveInc44AD": sold.at_6 + sold.at_8}}
    if earned := fees(n, p, "ScheduleBP.PersumptiveInc44ADA.GrsTrnOverBank44ADA"):
        out |= {"NatOfBus44ADA": codes(n, p.professions, "ada", "Profession", "ScheduleBP.NatOfBus44ADA", "CodeADA"),
                "PersumptiveInc44ADA": {"GrsReceipt": earned.total, "GrsTrnOverBank44ADA": earned.bank, "GrsTotalTrnOverInCash44ADA": earned.cash, "GrsTrnOverAnyOthMode44ADA": earned.other, "TotPersumptiveInc44ADA": earned.income}}
    carried = vehicles(n, p.goods_carriages, "ScheduleBP.GoodsDtlsUs44AE")
    if carried:
        out |= {"NatOfBus44AE": [{"NameOfBusiness": n.ask("bp.ae.name", "Goods vehicles: trade name", "ScheduleBP.NatOfBus44AE.NameOfBusiness", group=GROUP), "CodeAE": n.ask("bp.ae.code", "Goods vehicles: code of the trade", "ScheduleBP.NatOfBus44AE.CodeAE", group=GROUP)}],
                "GoodsDtlsUs44AE": carried}
    total = sum(x["PresumptiveIncome"] for x in carried)
    gst = [{"GSTINNo": n.ask(f"bp.gst.{i}.number", f"GST registration {i + 1}: GSTIN", "ScheduleBP.TurnoverGrsRcptForGSTIN.GSTINNo", group=GROUP),
            "AmtTurnGrossRcptGSTIN": n.ask(f"bp.gst.{i}.amount", f"GST registration {i + 1}: turnover in the GST returns of the year", "ScheduleBP.TurnoverGrsRcptForGSTIN.AmtTurnGrossRcptGSTIN", group=GROUP)}
           for i in range(n.count("bp.gst.count", "GST registrations: how many? Enter 0 if none", GROUP))]
    return {**out, "PersumptiveInc44AE": {"TotPersumInc44AE": total, "SalInterestByFirm": 0, "TotalPersumptiveInc": total, "IncChargeableUnderBus": r["business"]["income_from_business"]},
            "TurnoverGrsRcptForGSTIN": gst, "TotalTurnoverGrsRcptGSTIN": sum(x["AmtTurnGrossRcptGSTIN"] or 0 for x in gst) if gst else None, "FinanclPartclrOfBusiness": _particulars(n)}


def _particulars(n: Needs) -> dict:
    out = {}
    for total, lines in BOOKS.items():
        given = {place: n.ask(f"books.{place}", f"On 31 March 2026: {words}. Enter 0 if none", f"ScheduleBP.FinanclPartclrOfBusiness.{place}", group="Financial particulars", optional=not needed) for place, words, needed in lines}
        out |= {**given, total: sum(x or 0 for x in given.values())}
    return out


def _exempt(n: Needs, t: Itr4Taxpayer) -> dict | None:
    rows = [{"Category": "AGRI", "SubCategory": "10(1)", "OthAmount": t.agricultural_income}] if t.agricultural_income else []
    rows += exempt_income(n, "TaxExmpIntIncDtls.OthersInc.OthersIncDtls")
    return {"OthersInc": {"OthersIncDtls": rows, "OthersTotalTaxExe": sum(x["OthAmount"] or 0 for x in rows)}} if rows else None


def _credit_schedules(c: taxes.Credits) -> dict:
    def row(x: dict, who: dict) -> dict:
        return {**who, "TDSSection": x["section"], "TDSDeducted": x["tax"], "TDSClaimed": x["tax"], "GrossAmount": x["gross"], "HeadOfIncome": x["head"], "TDSCreditCarriedFwd": 0}
    return {
        "TDSonSalaries": small.salary_tds(c),
        "TDSonOthThanSals": {"TDSonOthThanSalDtls": [row(x, {"TANOfDeductor": x["tan"]}) for x in c.other], "TotalTDSonOthThanSals": sum(x["tax"] for x in c.other)} if c.other else None,
        "ScheduleTDS3Dtls": {"TDS3Details": [row(x, {"PANofTenant": x["pan"]}) for x in c.buyer], "TotalTDS3Details": sum(x["tax"] for x in c.buyer)} if c.buyer else None,
        "ScheduleTCS": {"TCS": [{**small.deductor(x), "Amtfrom26AS": x["tax"], "TotalTCS": x["tax"], "AmtTCSClaimedThisYear": x["tax"]} for x in c.tcs], "TotalSchTCS": c.collected} if c.tcs else None}
