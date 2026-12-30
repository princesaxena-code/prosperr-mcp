"""Types one of our ITR-4 taxpayers into the department's offline utility. The form has ITR-1's fields under other names, and the business."""
from . import offline, offline_itr1
from .offline_itr1 import PERSON, SALARY, TAX, VIA

INCOME = "Gross_Total_Income."
BUSINESS, REGIME = INCOME + "Income_From_BP.", PERSON + "FilingStatus.TaxRegimeDetails."
AD, ADA, AE = BUSINESS + "P44ADObject.PersumptiveInc44AD.", BUSINESS + "P44ADAObject.PersumptiveInc44ADA.", BUSINESS + "P44AEObject."
STATUS = {"individual": "I", "huf": "H", "firm": "F"}
INTEREST_ROWS = {"80EE": "Interest80EE", "80EEA": "Interest80EEA", "80EEB": "Interest80EEB"}


def _name(field: str) -> str:
    """ITR-1's field name turned into ITR-4's."""
    if field == SALARY + "Salary":
        return INCOME + "Income_From_Salary.NatureOfSalary"
    return field.replace(offline_itr1.INCOME + "Group.", INCOME + "Grp0.").replace(offline_itr1.INCOME + "LTCG112A.", "LTCG112A.").replace(offline_itr1.INCOME, INCOME)


LINES = {line: _name(field) for line, field in offline_itr1.LINES.items()} | {"income_from_business": BUSINESS + "IncChargeableUnderBus"}
DEDUCTIONS = {name: fields for name, fields in offline_itr1.DEDUCTIONS.items() if name != "80GGA"}  # not with business income


def _value(field: str, value):
    if field.endswith("OthersIncDtlsOthSrc"):
        return [{"Grp3": {k: row.pop(k) for k in ("OthSrcNatureDesc", "OthSrcOthAmount")}, **row} for row in value]
    for section, name in INTEREST_ROWS.items():
        if field == f"{VIA}Sec{section}.Schedule{section}.Schedule{section}Dtls":
            return [{name: row["InterestPaid"]} for row in value]
    return value


def _business(t, r) -> dict:
    p, worked = t.presumptive, r["business"]
    turnover, bank, cash = (sum(getattr(b, x) for b in p.businesses) for x in ("turnover", "received_through_bank", "received_in_cash"))
    receipts, in_cash = (sum(getattr(b, x) for b in p.professions) for x in ("receipts", "received_in_cash"))
    vehicles = [{"PresumptiveIncome": max(v.declared_profit or 0, v.months_owned * (round(v.gross_weight_kg) if v.gross_weight_kg > 12000 else 7500))}
                for v in p.goods_carriages]
    six = sum(-(-b.received_through_bank * 6 // 100) for b in p.businesses)
    return {AD + "Grp1.GrsTrnOverBank": bank, AD + "Grp1.GrsTotalTrnOverInCash": cash, AD + "Grp1.GrsTrnOverAnyOthMode": turnover - bank - cash,
            AD + "Grp2.PersumptiveInc44AD6Per": six, AD + "Grp2.PersumptiveInc44AD8Per": worked["income_44AD"] - six,  # the user types both, 6% and 8% or more
            ADA + "GrsTrnOverBank44ADA": receipts - in_cash, ADA + "GrsTotalTrnOverInCash44ADA": in_cash, ADA + "TotPersumptiveInc44ADA": worked["income_44ADA"],
            AE + "GoodsDtlsUs44AE": vehicles, AE + "PersumptiveInc44AE.SalInterestByFirm": sum(v["PresumptiveIncome"] for v in vehicles) - worked["income_44AE"]}


def _regime(t, r) -> dict:
    if t.status == "firm":
        return {}
    return {REGIME + "Form10IEAEarlierAYOldRegime": "N", REGIME + "F10IEACurrAYOldRegime": "Y" if r["regime"] == "old" else "N"}


def case(t, r) -> dict:
    like_itr1 = offline_itr1.case(t, r)
    data = {_name(field): _value(field, value) for field, value in like_itr1["data"].items() if not field.endswith("OptOutNewTaxRegime") and "80GGA" not in field}
    data |= {PERSON + "Status": STATUS[t.status]} | _regime(t, r) | _business(t, r)
    return like_itr1 | {"form": "itr4", "data": data, "want": [*LINES.values(), *(field for fields in DEDUCTIONS.values() for field in fields)]}


def interest_case(t, r) -> dict:
    """What the interest and fee formulas need, for offline.interest()."""
    like_itr1 = offline.itr1(t, r)
    total = "Total_Tax_Liability.Total_Int_fee."
    data = {_name(field).replace("Tax_Paid.TaxPayments.", "Tax_Paid.ScheduleIT."): _value(field, value) for field, value in like_itr1["data"].items()
            if not field.endswith(("OptOutNewTaxRegime", "SeventhProvisio139"))}
    business = _business(t, r)
    worked = {AD + "Grp2.TotPersumptiveInc44AD": r["business"]["income_44AD"], ADA + "TotPersumptiveInc44ADA": r["business"]["income_44ADA"],
              BUSINESS + "IncChargeableUnderBus": r["business"]["income_from_business"], total + "IntrstPayUs234C": r["interest_234C"], total + "LateFilingFee234F": r["fee_234F"],
              "LTCG112A.LongCap112A": t.ltcg_112a,
              "Total_Deductions.TotChapVIADeduct.DeductUndChapVIA.TotalChapVIADeductions": r["deductions_chapter_via"]["total_allowed"]}
    must = like_itr1["data"][PERSON + "FilingStatus.SeventhProvisio139"]
    return like_itr1 | {"form": "itr4", "data": data | {PERSON + "Status": STATUS[t.status], PERSON + "FilingStatus.SeventhProvisio139Details.SeventhProvisio139": must}
                        | _regime(t, r) | business | worked}


def differences(r, u: dict) -> dict:
    """As for ITR-1: {line: (ours, the utility's)} where they are more than Rs 12 apart."""
    names = {_name(field): field for field in offline_itr1.LINES.values()}
    u1 = {names.get(field, field): value for field, value in u.items()} | {field: 0 for field in offline_itr1.DEDUCTIONS["80GGA"]}
    found = offline_itr1.differences(r, u1)
    ours, theirs = r["business"]["income_from_business"], u[LINES["income_from_business"]]
    return found | ({"income_from_business": (ours, theirs)} if abs(ours - theirs) > 12 else {})
