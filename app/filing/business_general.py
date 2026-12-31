"""What ITR-3 asks about the businesses themselves: their codes, books and audit (Part A General 2), and the firms of a partner (Schedule IF)."""
from datetime import date

from prosperr.business.audit import books_needed, turnover_of
from prosperr.itr3.models import Itr3Taxpayer

from .needs import Needs
from .presumptive import codes

GROUP, AUDIT, FIRMS = "Business", "Audit", "Firms"
ONLY_A_PARTNER = "00001"
YES_NO = {"N": "No", "Y": "Yes"}
AT = "PartA_GEN2.AuditInfo"


def businesses(n: Needs, t: Itr3Taxpayer) -> dict:
    """The department's code for each trade."""
    rows = []
    for i, b in enumerate(t.businesses):
        def ask(key: str, label: str, place: str, hint=None, i=i, b=b):
            return n.ask(f"books.{i}.{key}", f"{b.name}: {label}", f"PartA_GEN2.NatOfBus.NatureOfBusiness.{place}", hint=hint, group=GROUP)
        rows.append({"Code": ask("code", "code of the trade", "Code"), "TradeName1": ask("trade", "trade name", "TradeName1", b.name[:125])})
    if t.firms and not rows and not t.presumptive.businesses and not t.presumptive.professions and not t.presumptive.goods_carriages:
        rows.append({"Code": ONLY_A_PARTNER, "TradeName1": "Share of income from firm only"})
    return {"NatureOfBusiness": rows}


def presumptive_codes(rows: dict) -> list[dict]:
    """The trades taxed at a presumed profit, which the profit and loss account names already."""
    return [{"Code": x[code], "TradeName1": x["NameOfBusiness"]} for part, code in (("NatOfBus44AD", "CodeAD"), ("NatOfBus44ADA", "CodeADA"), ("NatOfBus44AE", "CodeAE")) for x in rows.get(part) or []]


def audit(n: Needs, t: Itr3Taxpayer, r: dict) -> dict:
    reasons, own = r["audit_needed"], [x for x in r["audit_needed"] if x != "Another law requires an audit"]
    only_presumed = not t.businesses and not any(f.interest or f.pay for f in t.firms) and any((t.presumptive.businesses, t.presumptive.professions, t.presumptive.goods_carriages))
    hint = "Y" if t.businesses and books_needed(t, r["business"]["income_after_losses"]) else "N"
    out = {"LiableSec44AAflg": n.ask("audit.books", "Must books of account be kept (s.44AA)?", group=AUDIT, choices=YES_NO, hint=hint), "IncDclrdUs": "Y" if only_presumed else "N",
           "LiableSec44ABflg": "Y" if own else "N", "LiableSec92Eflg": "N", "AccountAuditFlag": "N"}
    turnover, _ = turnover_of(t.businesses)
    if not only_presumed:
        out["TotalSalesExcOneCr"] = "Upto1CR" if turnover <= 10_000_000 else "Upto10CR" if turnover <= 100_000_000 else "MoreThan10CR"
        if out["TotalSalesExcOneCr"] == "Upto10CR":
            out |= _cash(n, any(b.cash_over_5_percent for b in t.businesses))
    if own:
        out |= _report(n, own)
    if len(own) < len(reasons):
        def ask(key: str, label: str, place: str):
            return n.ask(f"audit.other.{key}", f"Audit under another law: {label}", f"{AT}.AuditReportDetails.{place}", group=AUDIT)
        out |= {"AccountAuditFlag": "Y", "AuditReportDetails": [{"AuditReportAct": ask("act", "which Act?", "AuditReportAct"), "AuditedSection": ask("section", "section of that Act", "AuditedSection"), "OthAuditDtlsOthThanITAct": "Y",
                                                                "DateOfAudit": _not_later(n, ask("date", "date of the report", "DateOfAudit"))}]}
    return out


def _cash(n: Needs, over: bool) -> dict:
    """The case says only that one of the two is above 5%."""
    choices = {"Upto5Per": "Up to 5%", "MoreThan5Per": "More than 5%"}
    out = {place: n.ask(f"audit.{place}", f"Share of cash in all {words} of the year", group=AUDIT, choices=choices) if over else "Upto5Per" for place, words in (("AgrOFAllAmtsRcvd", "receipts"), ("AgrOFAllPayMade", "payments"))}
    if over and None not in out.values() and "MoreThan5Per" not in out.values():
        n.case.append("The case says that more than 5% of the receipts or of the payments were in cash, but both answers here say up to 5%")
    return out


def _not_later(n: Needs, day: str | None) -> str | None:
    if day and day > date.today().isoformat():
        n.case.append("An audit report has a date that is still to come (portal rule 17)")
    return day


def _report(n: Needs, reasons: list[str]) -> dict:
    def ask(key: str, label: str, place: str, **more):
        return n.ask(f"audit.{key}", f"Tax audit: {label}", f"{AT}.{place}", group=AUDIT, **more)
    above = any("s.44AB(a)" in x or "s.44AB(b)" in x for x in reasons)
    presumed = [section for section in ("44AD", "44ADA", "44AE") if any(f"s.{section}" in x for x in reasons)]
    if any("80-IA" in x for x in reasons):
        n.cannot.append("An audit for the profits of a unit")
    kind = {"Cndnfor44AB": "bi"} if above or not presumed else {"Cndnfor44AB": "bii", "BiiDetails": {k: "Y" if k in presumed else "N" for k in ("44AD", "44ADA", "44AE", "44BB")}}
    return {**kind, "AuditAccountantFlg": "Y", "AuditReportFurnishDate": _not_later(n, ask("date", "date the report was filed", "AuditReportFurnishDate")), "AckNum44AB": ask("number", "acknowledgement number of the report", "AckNum44AB"),
            "AudFrmName": ask("firm", "name of the auditor's firm", "AudFrmName"), "AudFrmPAN": ask("pan", "PAN of the auditor's firm", "AudFrmPAN")}


def quantities(n: Needs, trades: bool, audited: bool) -> dict | None:
    """Part A-QD: the format wants it if the accounts must be audited."""
    if not trades or not audited:
        return None
    rows, at = [], "PARTA_QD.TradingConcern.QuantitDet"
    for i in range(n.count("quantity.count", "Goods traded in: how many principal items? Enter 0 if none", AUDIT)):
        def ask(key: str, label: str, place: str, i=i):
            return n.ask(f"quantity.{i}.{key}", f"Item {i + 1}: {label}", f"{at}.{place}", group=AUDIT)
        x = {"ItemName": ask("name", "name", "ItemName"), "UnitOfMeasure": ask("unit", "unit of measure", "UnitOfMeasure"), "OpeningStock": ask("opening", "quantity on 1 April 2025", "OpeningStock"),
             "PurchaseQty": ask("bought", "quantity bought", "PurchaseQty"), "SaleQty": ask("sold", "quantity sold", "SaleQty"), "ClgStock": ask("closing", "quantity on 31 March 2026", "ClgStock")}
        amounts = [x[k] or 0 for k in ("OpeningStock", "PurchaseQty", "SaleQty", "ClgStock")]
        rows.append({**x, "AnyShortExces": amounts[3] + amounts[2] - amounts[0] - amounts[1]})
    return {"TradingConcern": {"QuantitDet": rows}} if rows else None


def firms(n: Needs, t: Itr3Taxpayer) -> tuple[dict | None, dict]:
    """(Schedule IF, the same firms in Part A General)"""
    rows = []
    for i, f in enumerate(t.firms):
        def ask(key: str, label: str, place: str, hint=None, i=i, f=f):
            return n.ask(f"firm.{i}.{key}", f"{f.name}: {label}", f"ScheduleIF.PartnerFirmDetails.{place}", hint=hint, group=FIRMS)
        rows.append({"FirmName": f.name[:125], "FirmPAN": ask("pan", "PAN of the firm", "FirmPAN"), "IsLiableToAudit": "Y" if f.firm_is_audited else "N", "Sec92EFirmFlag": "Y" if f.firm_has_transfer_pricing_report else "N",
                     "ProfitSharePercent": ask("share", "share of profit, per cent", "ProfitSharePercent"), "ProfitShareAmt": f.share_of_profit, "IntrstAmtDueOrRecv": f.interest, "RemunernAmtDueOrRecv": f.pay,
                     "FirmCapBalOn31Mar": ask("capital", "capital in the firm on 31 March 2026", "FirmCapBalOn31Mar")})
    if not rows:
        return None, {"PartnerInFirmFlg": "N"}
    total = {name: sum(x[field] or 0 for x in rows) for name, field in (("TotalProfitShareAmt", "ProfitShareAmt"), ("TotalIntrstAmtDueOrRecv", "IntrstAmtDueOrRecv"), ("TotalRemunernAmtDueOrRecv", "RemunernAmtDueOrRecv"), ("TotalFirmCapBalOn31Mar", "FirmCapBalOn31Mar"))}
    return {"PartnerFirmDetails": rows, **total}, {"PartnerInFirmFlg": "Y", "PartnerInFirm": {"PartnerInFirmDtls": [{"NameOfFirm": x["FirmName"], "PAN": x["FirmPAN"]} for x in rows]}}


def presumed(n: Needs, t: Itr3Taxpayer, turnover, fees, vehicles) -> dict:
    """Lines 61 to 63 of the profit and loss account. The three helpers are those of presumptive.py."""
    p, out = t.presumptive, {}
    if sold := turnover(n, p):
        out |= {"NatOfBus44AD": codes(n, p.businesses, "ad", "Business", "PARTA_PL.NatOfBus44AD", "CodeAD"),
                "PersumptiveInc44AD": {"GrsTrnOverOrReceipt": sold.total, "GrsTrnOverBank": sold.bank, "GrsTotalTrnOverInCash": sold.cash, "GrsTrnOverAnyOthMode": sold.other, "PersumptiveInc44AD6Per": sold.at_6, "PersumptiveInc44AD8Per": sold.at_8,
                                       "TotPersumptiveInc44AD": sold.at_6 + sold.at_8}}
    if earned := fees(n, p, "PARTA_PL.PersumptiveInc44ADA.GrsTrnOverBank44ADA"):
        out |= {"NatOfBus44ADA": codes(n, p.professions, "ada", "Profession", "PARTA_PL.NatOfBus44ADA", "CodeADA"),
                "PersumptiveInc44ADA": {"GrsReceipt": earned.total, "GrsTrnOverBank44ADA": earned.bank, "GrsTotalTrnOverInCash44ADA": earned.cash, "GrsTrnOverAnyOthMode44ADA": earned.other, "TotPersumptiveInc44ADA": earned.income}}
    if carried := vehicles(n, p.goods_carriages, "PARTA_PL.GoodsDtlsUs44AE"):
        total = sum(x["PresumptiveIncome"] for x in carried)
        name, code = (n.ask(f"bp.ae.{key}", f"Goods vehicles: {words}", f"PARTA_PL.NatOfBus44AE.{place}", group=GROUP) for key, words, place in (("name", "trade name", "NameOfBusiness"), ("code", "code of the trade", "CodeAE")))
        out |= {"NatOfBus44AE": [{"NameOfBusiness": name, "CodeAE": code}], "GoodsDtlsUs44AE": carried, "TotalNumOfMonths": sum(x["HoldingPeriod"] for x in carried), "TotalPrsumptvIncUs44EGoods": total, "TotalPrsumptvIncUs44E": total}
    return out
