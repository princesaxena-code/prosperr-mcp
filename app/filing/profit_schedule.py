"""Schedule BP of ITR-3, from the profit in the books to the income of the head, and Schedule OI (Other Information), which names each amount that was not allowed."""
from datetime import date
from typing import NamedTuple

from prosperr.business.adjustments import added_income, not_allowed, unpaid
from prosperr.business.models import Business
from prosperr.itr3.models import Itr3Taxpayer

from .accounts import GROUP, Accounts
from .needs import Needs, put

# {what the case calls it: its place in Schedule OI}
NOT_ALLOWED = {
    "personal": "AmtDisallUs37.PersonalExp", "capital": "AmtDisallUs37.CapitalNatureExp", "not_for_business": "AmtDisallUs37.BusOrProfessnExp", "penalties_and_offences": "AmtDisallUs37.LawVoilatPenalExp", "other": "AmtDisallUs37.OthAmtNotAllowUs37",
    "income_tax": "AmtDisallUs40.TaxAmtOnProfits", "tds_not_paid_non_residents": "AmtDisallUs40.NonCompChapXVIIBAmt", "tds_not_paid_residents": "AmtDisallUs40.NonComp40aiiChapXVIIBAmt",
    "salary_abroad_without_tds": "AmtDisallUs40.NonComp40aiiiChapXVIIBAmt", "tax_on_employees_perquisites": "AmtDisallUs40.OthDisallow",
    "too_much_to_relatives": "AmtDisallUs40A.AmtPaidUs40A2b", "cash_payments": "AmtDisallUs40A.AmtGT20kCash", "gratuity_provision": "AmtDisallUs40A.ProvPmtGrat", "unapproved_funds": "AmtDisallUs40A.ContToSetupTrust",
    "expected_losses": "AmtDisallUs36.MrktLossOthExpLossICDS", "provisions_and_reserves": "AmtDisallUs36.BadDebtDoubtProvn", "interest_before_use": "AmtDisallUs36.IntOnBorrCap", "employer_nps": "AmtDisallUs36.PensionSchemeSec80CCD",
    "employees_fund_share_late": "AmtDisallUs36.EmpContributionCredits", "to_exempt_income": "AmountOfExpDisAllwUs14A"}
UNPAID = {"tax_or_duty": "TaxDutyCesAmt", "employer_fund_contribution": "ContToEmpPFSFGF", "bonus": "EmpBonusComm", "loan_interest": "IntPayaleToFI", "leave_pay": "LeaveEncashPayable", "railways": "RailwayAssetsPayable",
          "micro_or_small_supplier": "MSEPayable"}
DUES = {"TaxDutyCesAmt": "Tax, duty or cess", "ContToEmpPFSFGF": "Provident fund and other funds for staff", "EmpBonusComm": "Bonus or commission to staff", "IntPayaleToFI": "Interest to a public financial institution",
        "SumPayaleLoanBrToFinComp": "Interest to a finance company", "IntPayaleToFISchBank": "Interest to a bank", "LeaveEncashPayable": "Leave pay", "MSEPayable": "Micro and small suppliers"}
SECTION_41 = ("liabilities_given_up", "bad_debts_recovered", "research_assets_sold")
SECTION_28 = ("benefits_in_kind", "not_competing", "compensation", "keyman_policy", "stock_turned_into_investment", "specified_business_assets_sold")
HEADS = {"salary": "Salary", "house_property": "HouseProperty", "capital_gains": "CapitalGains", "dividend_and_interest": "OtherSources", "exempt": "exempt"}  # income in the books that is not of this head
TOTALS = {"NoCredToPLAmt": "TotNoCredToPLAmt", "AmtDisallUs36": "TotAmtDisallUs36", "AmtDisallUs37": "TotAmtDisallUs37", "AmtDisallUs40": "TotAmtDisallUs40", "AmtDisallUs40A": "TotAmtDisallUs40A"}


class Profit(NamedTuple):
    schedule: dict
    other_information: dict | None
    ordinary: int  # line A36
    speculation: int  # line B42
    exempt_in_books: int


def _ordinary(t: Itr3Taxpayer) -> list[tuple[int, Business]]:
    return [(i, b) for i, b in enumerate(t.businesses) if b.kind in ("business", "profession")]


def other_information(n: Needs, t: Itr3Taxpayer, due: date, stock: int) -> dict:
    oi = n.form.empty("PARTA_OI")

    def add(path: str, amount: int) -> None:
        box = oi
        *steps, last = path.split(".")
        for step in steps:
            box = box[step]
        box[last] = box.get(last, 0) + amount
    for i, b in _ordinary(t):
        for name, amount in {**not_allowed(b.not_allowed), **{k: v for k, v in unpaid([], b.employees_fund_shares, due).items()}}.items():
            add(NOT_ALLOWED[name], amount)
        for d in b.unpaid_dues:
            place = UNPAID[d.kind]
            if amount := sum(unpaid([d], [], due).values()):
                if d.kind == "loan_interest":
                    place = n.ask(f"books.{i}.lender.{d.amount}", f"{b.name}: unpaid interest of Rs {d.amount} on a loan: who is the lender?", group=GROUP, choices={"IntPayaleToFISchBank": "A bank", "SumPayaleLoanBrToFinComp": "A finance company", "IntPayaleToFI": "A public financial institution"}) or place
                add(f"AmtDisall43B.AmtUs43B.{place}", amount)
        for name, amount in added_income(b.added_income).items():
            if name in SECTION_41:
                add("ProfTaxAmtUs41", amount)
            elif name in SECTION_28:
                add("NoCredToPLAmt.Section28Items", amount)
            elif name == "other":
                add("NoCredToPLAmt.OthItemInc", amount)
        if paid := b.also_allowed.earlier_dues_now_paid:
            place = n.ask(f"books.{i}.dues", f"{b.name}: dues of earlier years of Rs {paid}, paid this year: what kind?", group=GROUP, choices=DUES) or "TaxDutyCesAmt"
            add(f"AmtDisallUs43BPyNowAll.AmtUs43B.{place}", paid)
        add("AmtDisallUs40.AmtDisallUs40PyNowAll", b.also_allowed.earlier_tds_now_paid)
    for part, total in TOTALS.items():
        oi[part][total] = sum(v for k, v in oi[part].items() if k not in (total, "AmtDisallUs40PyNowAll"))
    for part in ("AmtDisallUs43BPyNowAll", "AmtDisall43B"):
        oi[part]["AmtUs43B"]["TotAmtUs43b"] = sum(v for k, v in oi[part]["AmtUs43B"].items() if k != "TotAmtUs43b")

    def changed(key: str, question: str) -> str | None:
        answer = n.ask(f"books.{key}", question, group=GROUP, choices={"N": "No", "Y": "Yes"})
        if answer == "Y":
            n.cannot.append("A change in the method of accounting or of valuing stock")
        return answer
    oi |= {"MethodOfAcct": n.ask("books.method", "How are the accounts kept?", "PARTA_OI.MethodOfAcct", group=GROUP, choices={"MERC": "Mercantile: as income is earned and expenses fall due", "CASH": "Cash: as money comes and goes"}),
           "ChangeInAcctMethFlg": changed("method_changed", "Has the method of accounting changed since last year?"), "ScheduleTPSAFlg": "N"}
    if stock:
        way = {"1": "Cost or market price, whichever is less", "2": "Cost", "3": "Market price"}
        oi["MethodOfValClgStk"] = {**{place: n.ask(f"books.{place}", f"Closing stock of {words}: how is it valued?", f"PARTA_OI.MethodOfValClgStk.{place}", group=GROUP, choices=way) for place, words in (("ValRawMaterial", "raw materials"), ("ValFinishedGoods", "finished goods"))},
                                   "ChngStockValMetFlg": changed("stock_changed", "Has the way of valuing stock changed since last year?"), "EffectOnPL": 0, "DecProOrIncLossUs145_A": 0}
    return oi


def profit_schedule(n: Needs, t: Itr3Taxpayer, r: dict, a: Accounts, depreciation: int, oi: dict | None) -> Profit:
    rows, presumed = [b for _, b in _ordinary(t)], r["business"]["presumptive"]
    by_section = {"44AD": presumed["44AD"], "44ADA": presumed["44ADA"], "44AE": presumed["44AE"]}
    given = sum(by_section.values())
    away = _taxed_elsewhere(n, t, a.dividends)
    info = oi or n.form.empty("PARTA_OI")
    m = n.form.empty("ITR3ScheduleBP.BusinessIncOthThanSpec")
    line_1 = a.before_tax + given + a.without_books + a.speculation
    balance = line_1 - a.speculation - away.other_heads - given - away.exempt
    disallowed = info["AmountOfExpDisAllwUs14A"]
    spent = sum(away.expenses.values()) + disallowed
    after_depreciation = balance + spent + a.depreciation - depreciation
    parts = {"AmtDebPLDisallowUs36": info["AmtDisallUs36"]["TotAmtDisallUs36"], "AmtDebPLDisallowUs37": info["AmtDisallUs37"]["TotAmtDisallUs37"], "AmtDebPLDisallowUs40": info["AmtDisallUs40"]["TotAmtDisallUs40"],
             "AmtDebPLDisallowUs40A": info["AmtDisallUs40A"]["TotAmtDisallUs40A"], "AmtDebPLDisallowUs43B": info["AmtDisall43B"]["AmtUs43B"]["TotAmtUs43b"], "DeemIncUs41": info["ProfTaxAmtUs41"],
             "DeemIncUs43CA": sum(added_income(b.added_income).get("property_below_stamp_value", 0) for b in rows), "AnyOthIncNotInclInExpDisallowPL": info["NoCredToPLAmt"]["TotNoCredToPLAmt"]}
    firm_part = sum(f.not_allowed_to_firm for f in t.firms)
    off = {"AmtDisallUs40NowAllow": info["AmtDisallUs40"]["AmtDisallUs40PyNowAll"], "AmtDisallUs43BNowAllow": info["AmtDisallUs43BPyNowAll"]["AmtUs43B"]["TotAmtUs43b"], "AnyOthAmtAllDeduct": sum(b.also_allowed.other for b in rows) + firm_part}
    before_presumed = after_depreciation + sum(parts.values()) - sum(off.values())
    net = before_presumed + given
    main = put(m, {
        "ProfBfrTaxPL": line_1, "NetPLFromSpecBus": a.speculation, "IncRecCredPLOthHeadDtls": away.income, "PLUs44sChapXIIG": given, "ProfitLossInclRefrdSec": {f"ProfitLossUs{k}": v for k, v in by_section.items()},
        "IncCredPL": {"OtherExmptIncDtl": {"OperatingDividendName": "Dividend", "OperatingDividendAmt": 0, "OtherExmptIncDtls": [{"OperatingRevenueName": "Exempt income", "OperatingRevenueAmt": away.exempt}] if away.exempt else None},
                      "OthExempInc": away.exempt, "TotExempIncPL": away.exempt},
        "BalancePLOthThanSpecBus": balance, "ExpDebToPLOthHeadDtls": {k: v for k, v in away.expenses.items() if k != "exempt"}, "ExpDebToPLExemptInc": away.expenses.get("exempt", 0), "ExpDebToPLExemptIncDisAllwUs14A": disallowed, "TotExpDebPL": spent,
        "AdjustedPLOthThanSpecBus": balance + spent, "DepreciationDebPLCosAct": a.depreciation, "DepreciationAllowITAct32": {"DepreciationAllowUs32_1_ii": depreciation, "TotDeprAllowITAct": depreciation}, "AdjustPLAfterDeprOthSpecInc": after_depreciation,
        **parts, "AnyOthIncNotInclInOthers": parts["AnyOthIncNotInclInExpDisallowPL"], "TotAfterAddToPLDeprOthSpecInc": sum(parts.values()), **off, "TotDeductionAmts": sum(off.values()), "PLAftAdjDedBusOthThanSpec": before_presumed,
        "DeemedProfitBusUs": {**{f"Section{k}": v for k, v in by_section.items()}, "TotDeemedProfitBusUs": given}, "NetPLAftAdjBusOthThanSpec": net, "NetPLBusOthThanSpec7A7B7C": net, "IncomeOtherThanRule": net})
    spec = _speculation(t, a, r)
    speculation = spec["AdjustedPLFrmSpecuBus"]
    schedule = put(n.form.empty("ITR3ScheduleBP"), {"BusinessIncOthThanSpec": main, "SpecBusinessInc": spec, "IncChrgUnHdProftGain": net + max(0, speculation),  # a speculation loss stands apart
                                                                  "BusSetoffCurrYr": _set_off(r, net, speculation)})
    return Profit(schedule, oi, net, speculation, away.exempt)


class _Away(NamedTuple):
    income: dict[str, int]
    other_heads: int
    exempt: int
    expenses: dict[str, int]


def _taxed_elsewhere(n: Needs, t: Itr3Taxpayer, dividends: int) -> _Away:
    income, expenses, exempt = dict.fromkeys(("Salary", "HouseProperty", "CapitalGains", "OtherSources"), 0), {}, 0
    for i, b in _ordinary(t):
        x = b.taxed_elsewhere
        if x.crypto_and_flat_rates:
            n.cannot.append("Crypto and other income at flat rates in the accounts of a business")
        if x.presumptive_or_partner:
            n.case.append(f"{b.name}: leave out of its net_profit what is entered under presumptive income or firms, with presumptive_or_partner at 0")
        for name, place in HEADS.items():
            amount = getattr(x, name)
            if name == "exempt":
                exempt += amount
            elif amount >= 0:
                income[place] += amount
            else:  # a loss on investments, debited to the accounts
                expenses[place] = expenses.get(place, 0) - amount
        if x.expenses_for_them:
            has = {place: name.replace("_", " ") for name, place in HEADS.items() if getattr(x, name)} or {place: name.replace("_", " ") for name, place in HEADS.items()}
            place = next(iter(has)) if len(has) == 1 else n.ask(f"books.{i}.for_them", f"{b.name}: expenses of Rs {x.expenses_for_them} for income of other heads: for which income?", group=GROUP, choices=has)
            expenses[place or "OtherSources"] = expenses.get(place or "OtherSources", 0) + x.expenses_for_them
    share = min(dividends, income["OtherSources"])
    return _Away({**income, "Dividend": share, "OtherThanDividend": income["OtherSources"] - share}, sum(income.values()), exempt, expenses)


def _speculation(t: Itr3Taxpayer, a: Accounts, r: dict) -> dict:
    lines = [x for b, x in zip(t.businesses, r["business"]["businesses"]) if b.kind == "speculation"]
    add, off = sum(sum(x["not_allowed"].values()) + sum(x["added_income"].values()) for x in lines), sum(sum(x["also_allowed"].values()) for x in lines)
    return {"NetPLFrmSpecBus": a.speculation, "AdditionUs28to44DA": add, "DeductUs28to44DA": off, "AdjustedPLFrmSpecuBus": a.speculation + add - off}


def _set_off(r: dict, net: int, speculation: int) -> dict:
    """Table E: a loss of the ordinary business against profit from speculation."""
    used = r["losses_set_off_against"].get("business_loss", {}).get("speculation", 0)
    loss = max(0, -net)
    row = {"IncOfCurYrUnderThatHead": max(0, speculation), "BusLossSetoff": used, "IncOfCurYrAfterSetOff": max(0, speculation) - used}
    return {"LossSetOffOnBusLoss": loss, "SpeculativeInc": row, "TotLossSetOffOnBus": used, "LossRemainSetOffOnBus": loss - used}
