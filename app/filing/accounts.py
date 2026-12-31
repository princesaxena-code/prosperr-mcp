"""The accounts in ITR-3: trading account, profit and loss account and balance sheet. The case holds only each business's turnover and profit,
so the lines between are asked for, and whatever they leave open has to be named by the user."""
from typing import NamedTuple

from prosperr.itr3.models import Itr3Taxpayer

from .needs import Needs, put

GROUP, SHEET = "Accounts", "Balance sheet"
TRADE = (  # (place in the trading account, words, what it does to the gross profit)
    ("ClsngStckOfFinishedStcks", "closing stock", 1), ("OpngStckOfFinishedStcks", "opening stock", -1), ("Purchases", "purchases", -1),
    ("CarriageInward", "carriage inward", -1), ("PowerAndFuel", "power and fuel for the goods", -1))
INCOME = (("RentInc", "rent received"), ("Comissions", "commission received"), ("Dividends", "dividends"), ("InterestInc", "interest received"), ("ProfitOnSaleFixedAsset", "profit on assets sold"),
          ("ProfitOnInvChrSTT", "profit on listed investments"), ("ProfitOnOthInv", "profit on other investments"), ("ProfitOnCurrFluct", "profit on currency"), ("ProfitOnAgriIncome", "farm income"))
EXPENSES = (("Freight", "freight"), ("ConsumptionOfStores", "stores and spares"), ("PowerFuel", "electricity and fuel"), ("RentExpdr", "rent"), ("RepairsBldg", "repairs of buildings"), ("RepairMach", "repairs of machinery"),
            ("EmployeeComp.SalsWages", "salaries and wages"), ("EmployeeComp.Bonus", "bonus to staff"), ("EmployeeComp.ContToPF", "employer's provident fund"), ("EmployeeComp.OthEmpBenftExpdr", "other benefits of staff"),
            ("Insurances.OthInsur", "insurance"), ("StaffWelfareExp", "staff welfare"), ("Entertainment", "entertainment"), ("Conference", "conferences"), ("SalePromoExp", "sales promotion"), ("Advertisement", "advertising"),
            ("CommissionExpdrDtls.Others", "commission paid in India"), ("RoyalityDtls.Others", "royalty paid in India"), ("ProfessionalConstDtls.Others", "professional fees paid in India"), ("HotelBoardLodge", "hotels"),
            ("TravelExp", "travel"), ("ForeignTravelExp", "travel abroad"), ("ConveyanceExp", "conveyance"), ("TelephoneExp", "telephone and internet"), ("Gift", "gifts"), ("Donation", "donations"),
            ("RatesTaxesPays.ExciseCustomsVAT.OthDutyTaxCess", "rates and taxes"), ("AuditFee", "audit fee"), ("ProvForBadDoubtDebt", "provision for doubtful debts"), ("InterestExpdrtDtls.Others", "interest paid in India"))
INNER_TOTALS = {"EmployeeComp": "TotEmployeeComp", "Insurances": "TotInsurances", "CommissionExpdrDtls": "Total", "RoyalityDtls": "Total", "ProfessionalConstDtls": "Total", "InterestExpdrtDtls": "InterestExpdr"}
OWNED = {  # (place below its part of the balance sheet, words); the format's totals are worked out in balance_sheet()
    "funds": (("PropFund.PropCap", "own capital"), ("PropFund.ResrNSurp.OthResr", "reserves"), ("LoanFunds.SecrLoan.RupeeLoan.FrmBank", "secured loans from banks"), ("LoanFunds.SecrLoan.RupeeLoan.FrmOthrs", "secured loans from others"),
              ("LoanFunds.UnsecrLoan.FrmBank", "unsecured loans from banks"), ("LoanFunds.UnsecrLoan.FrmOthrs", "unsecured loans from others"), ("Advances.FromPrsn", "advances from relatives and related concerns"), ("Advances.FromOthers", "advances from others")),
    "fixed": (("GrossBlock", "fixed assets at cost"), ("CapWrkProg", "assets under construction")),
    "invested": (("LongTermInv.GovtOthSecQuoted", "long-term investments, quoted"), ("LongTermInv.GovOthSecUnQoted", "long-term investments, unquoted"), ("TradeInv.EquityShares", "short-term investments in shares")),
    "current": (("Inventories.StoresConsumables", "stock of stores"), ("Inventories.RawMatl", "stock of raw material"), ("Inventories.StkInProcess", "goods in process"), ("Inventories.FinOrTradGood", "stock of goods"), ("SndryDebtors", "owed by customers"),
                ("CashOrBankBal.CashinHand", "cash in hand"), ("CashOrBankBal.BankBal", "bank balance"), ("OthCurrAsset", "other current assets")),
    "lent": (("AdvRecoverable", "advances to recover"), ("Deposits", "deposits given"), ("BalWithRevAuth", "tax paid in advance and refunds due")),
    "owed": (("CurrLiabilities.SundryCred", "owed to suppliers"), ("CurrLiabilities.AccrIntNotDue", "interest not yet due"), ("Provisions.ITProvision", "provision for income tax"), ("Provisions.OthProvision", "other provisions")),
    "other": (("AccumaltedLosses", "losses of earlier years not yet written off"),)}
WITHOUT_BOOKS = (("TotSundryDbtAmt", "owed by customers"), ("TotSundryCrdAmt", "owed to suppliers"), ("TotStkInTradAmt", "stock"), ("CashBalAmt", "cash in hand"))


class Accounts(NamedTuple):
    trading: dict
    profit_and_loss: dict
    before_tax: int  # line 53
    without_books: int  # line 64(iii)
    speculation: int
    depreciation: int  # line 52
    dividends: int  # in the account, for the split in Schedule BP
    stock: int  # closing stock, whose method of valuation is asked
    any_books: bool
    without_books_kept: bool  # a business without them


def _set(box: dict, path: str, amount: int) -> None:
    *steps, last = path.split(".")
    for step in steps:
        box = box.setdefault(step, {})
    box[last] = box.get(last, 0) + amount


def accounts(n: Needs, t: Itr3Taxpayer, must_have_books: bool) -> Accounts:
    trade, credit, debit = n.form.empty("TradingAccount"), n.form.empty("PARTA_PL.CreditsToPL"), n.form.empty("PARTA_PL.DebitsToPL")
    plain, spec = n.form.empty("PARTA_PL.NoBooksOfAccPL"), dict.fromkeys(("turnover", "gross", "spent"), 0)
    more_income, more_expenses, kept = [], [], []
    gross = futures = 0
    for i, b in enumerate(t.businesses):
        key, name = f"books.{i}", b.name
        if b.kind == "speculation":
            spent = n.ask(f"{key}.spent", f"{name}: expenses taken off its result of Rs {b.net_profit}. Enter 0 if none", "PARTA_PL.Expenditure", group=GROUP) or 0
            spec = {"turnover": spec["turnover"] + b.turnover, "gross": spec["gross"] + b.net_profit + spent, "spent": spec["spent"] + spent}
            continue
        way = _way(n, b, key, must_have_books)
        if way is None:  # what else to ask depends on it
            continue
        if way == "no books":
            _without_books(n, b, key, plain)
            continue
        shares = way == "futures"
        kept.append(b)
        if shares:
            spent = n.ask(f"{key}.spent", f"{name}: brokerage and other expenses taken off its result of Rs {b.net_profit}. Enter 0 if none", "PARTA_PL.Expenditure", group=GROUP) or 0
            _set(trade, "TurnoverFutureTrd", b.turnover)
            futures += b.net_profit + spent + b.depreciation_in_books
            _set(trade, "IncomeFutureTrd", b.net_profit + spent + b.depreciation_in_books)
            if spent:
                more_expenses.append({"ExpenseNature": "Expenses of trading in futures and options", "Amount": spent})
            continue
        gross += _with_books(n, b, key, trade, credit, debit, more_income, more_expenses)
    interest, pay, own = (sum(getattr(f, name) for f in t.firms) for name in ("interest", "pay", "expenses"))
    if own:
        more_expenses.append({"ExpenseNature": "Expenses to earn interest and pay from firms", "Amount": own})
    _close_trading(trade, gross)
    depreciation = sum(b.depreciation_in_books for b in kept)
    others = credit["OthIncome"]
    others |= {"OtherIncDtls": more_income, "MiscOthIncome": sum(x["Amount"] or 0 for x in more_income) + interest + pay, "AmtofInterest": interest, "AmtofRem": pay}
    others["TotOthIncome"] = sum(others[k] for k, _ in INCOME) + others["MiscOthIncome"]
    credit |= {"GrossProfitTrnsfFrmTrdAcc": gross + futures}
    credit["TotCreditsToPL"] = gross + futures + others["TotOthIncome"]
    before_tax = _close_debits(debit, credit["TotCreditsToPL"], more_expenses, depreciation)
    net = spec["gross"] - spec["spent"]
    if spec["gross"] > spec["turnover"]:
        n.case.append("Speculation: its profit before expenses is more than its turnover (portal rule 133)")
    plain["TotBusinessProfession"] = plain["NetProfit"] + plain["NetProfitPrf"]
    account = {"CreditsToPL": credit, "DebitsToPL": debit, "TaxProvAppr": _after_tax(n, before_tax, bool(kept)), "NoBooksOfAccPL": plain, "TurnverFrmSpecActivity": spec["turnover"], "GrossProfit": spec["gross"],
               "Expenditure": spec["spent"], "NetIncomeFrmSpecActivity": net}
    return Accounts(trade, account, before_tax, plain["TotBusinessProfession"], net, depreciation, others["Dividends"], trade.get("ClsngStckOfFinishedStcks", 0), bool(kept or t.firms), any(plain.values()))


def _way(n: Needs, b, key: str, must_have_books: bool) -> str | None:
    """How the business appears in the accounts."""
    futures = n.ask(f"{key}.futures", f"{b.name}: is it trading in futures and options?", group=GROUP, choices={"N": "No", "Y": "Yes"}) if b.kind == "business" else "N"
    if futures != "N":
        return futures and "futures"
    kept = "Y" if must_have_books else n.ask(f"{key}.kept", f"{b.name}: are books of account kept?", group=GROUP, choices={"Y": "Yes", "N": "No"})
    return kept and ("books" if kept == "Y" else "no books")


def _without_books(n: Needs, b, key: str, plain: dict) -> None:
    if b.net_profit < 0:
        n.case.append(f"{b.name}: the format shows a loss only from books of account")
    if b.depreciation_in_books:
        n.case.append(f"{b.name}: without books, enter the profit before depreciation and leave depreciation_in_books at 0")
    end = "Prf" if b.kind == "profession" else ""
    bank = n.ask(f"{key}.bank", f"{b.name}: how much of the receipts of Rs {b.turnover} came through a bank or another electronic way?", "PARTA_PL.NoBooksOfAccPL.GrsRcptAccPayeeOrBankMode", group=GROUP)
    gross = n.ask(f"{key}.gross", f"{b.name}: gross profit, before the expenses that leave a net profit of Rs {b.net_profit}", "PARTA_PL.NoBooksOfAccPL.GrossProfit", group=GROUP)
    if bank is not None and bank > b.turnover:
        n.case.append(f"{b.name}: more came through a bank than its receipts in all")
    if gross is not None and not b.net_profit <= gross <= b.turnover:
        n.case.append(f"{b.name}: the gross profit has to lie between the net profit and the receipts (portal rules 122 to 125)")
    bank, gross = bank or 0, gross or 0
    for name, amount in (("GrossReceipt", b.turnover), ("GrsRcptAccPayeeOrBankMode", bank), ("GrsRcptOtherMode", b.turnover - bank), ("GrossProfit", gross), ("Expenses", gross - b.net_profit), ("NetProfit", b.net_profit)):
        plain[name + end] += amount


def _with_books(n: Needs, b, key: str, trade: dict, credit: dict, debit: dict, more_income: list, more_expenses: list) -> int:
    """Adds one business to the accounts and returns its gross profit."""
    def ask(place: str, words: str, at: str) -> int:
        return n.ask(f"{key}.{place}", f"{b.name}: {words}", f"{at}.{place}", group=GROUP, optional=True) or 0
    if b.kind == "profession":
        _set(trade, "GrossRcptFromProfession", b.turnover)
    else:
        services = ask("SaleOfServices", f"part of the sales of Rs {b.turnover} that is for services", "TradingAccount")
        if services > b.turnover:
            n.case.append(f"{b.name}: sales of services are more than all its sales")
        _set(trade, "SaleOfServices", services)
        _set(trade, "SaleOfGoods", b.turnover - services)
    gross = b.turnover
    for place, words, sign in TRADE:
        amount = ask(place, words, "TradingAccount")
        _set(trade, place, amount)
        gross += sign * amount
    left = gross - b.net_profit - b.depreciation_in_books
    for place, words in INCOME:
        amount = ask(place, words, "PARTA_PL.CreditsToPL.OthIncome")
        credit["OthIncome"][place] += amount
        left += amount
    for place, words in EXPENSES:
        amount = ask(place, words, "PARTA_PL.DebitsToPL")
        _set(debit, place, amount)
        left -= amount
    # What the lines leave open is asked for by name, never put under a heading of our own.
    if left > 0:
        what = f"{b.name}: expenses of Rs {left} that no line of the accounts shows yet"
        more_expenses += [{"ExpenseNature": n.ask(f"{k}.text", f"{what}: what for?", "PARTA_PL.DebitsToPL.OtherExpensesDtls.ExpenseNature", group=GROUP), "Amount": x} for k, x in n.rows(f"{key}.expense", what, left, GROUP)]
    elif left < 0:
        what = f"{b.name}: income of Rs {-left} that no line of the accounts shows yet"
        more_income += [{"NatureOfIncome": n.ask(f"{k}.text", f"{what}: from what?", "PARTA_PL.CreditsToPL.OthIncome.OtherIncDtls.NatureOfIncome", group=GROUP), "Amount": x} for k, x in n.rows(f"{key}.income", what, -left, GROUP)]
    return gross


def _close_trading(trade: dict, gross: int) -> None:
    sales = trade.get("SaleOfGoods", 0) + trade.get("SaleOfServices", 0)
    revenue = sales + trade.get("GrossRcptFromProfession", 0)
    direct = trade.get("CarriageInward", 0) + trade.get("PowerAndFuel", 0)
    trade |= {"SalesGrossReceiptsTotal": sales, "TotRevenueFrmOperations": revenue, "TardingAccTotCred": revenue + trade.get("ClsngStckOfFinishedStcks", 0), "DirectExpenses": direct, "DirectExpensesTotal": 0, "GrossProfitFrmBusProf": gross}


def _close_debits(debit: dict, credits: int, more: list, depreciation: int) -> int:
    """Fills the totals and returns the profit before tax."""
    for part, total in INNER_TOTALS.items():
        debit[part][total] = sum(v for k, v in debit[part].items() if k not in (total, "AmtPaidToNonRes"))
    duties = debit["RatesTaxesPays"]["ExciseCustomsVAT"]
    duties["TotExciseCustomsVAT"] = duties["OthDutyTaxCess"]
    debit |= {"OtherExpensesDtls": more, "OtherExpenses": sum(x["Amount"] or 0 for x in more)}
    interest = debit["InterestExpdrtDtls"]["InterestExpdr"]
    last = ("PBIDTA", "PBT", "DepreciationAmort", "InterestExpdrtDtls")
    spent = sum(v for k, v in debit.items() if isinstance(v, int) and k not in last) + debit["EmployeeComp"]["TotEmployeeComp"] + debit["Insurances"]["TotInsurances"] + duties["TotExciseCustomsVAT"]
    spent += sum(debit[part]["Total"] for part in ("CommissionExpdrDtls", "RoyalityDtls", "ProfessionalConstDtls"))
    debit |= {"PBIDTA": credits - spent, "DepreciationAmort": depreciation, "PBT": credits - spent - interest - depreciation}
    return debit["PBT"]


def _after_tax(n: Needs, before_tax: int, books: bool) -> dict:
    out = n.form.empty("PARTA_PL.TaxProvAppr")
    if books:
        for place, words in (("ProvForCurrTax", "provision for income tax of the year"), ("BalBFPrevYr", "profit brought forward from last year"), ("TrfToReserves", "profit moved to reserves")):
            out[place] = n.ask(f"books.{place}", f"All businesses: {words}", f"PARTA_PL.TaxProvAppr.{place}", group=GROUP, optional=True) or 0
    after = before_tax - out["ProvForCurrTax"]
    return out | {"ProfitAfterTax": after, "AmtAvlAppr": after + out["BalBFPrevYr"], "ProprietorAccBalTrf": after + out["BalBFPrevYr"] - out["TrfToReserves"]}


def balance_sheet(n: Needs, books: bool, others: bool) -> dict:
    """`books`: a business with books, or a partner's account. `others`: one without."""
    out = n.form.empty("PARTA_BS")
    if others:
        out["NoBooksOfAccBS"] = {place: n.ask(f"sheet.{place}", f"Businesses without books, on 31 March 2026: {words}. Enter 0 if none", f"PARTA_BS.NoBooksOfAccBS.{place}", group=SHEET) for place, words in WITHOUT_BOOKS}
    if not books:
        return out
    at = {"funds": "FundSrc", "fixed": "FundApply.FixedAsset", "invested": "FundApply.Investments", "current": "FundApply.CurrAssetLoanAdv.CurrAsset", "lent": "FundApply.CurrAssetLoanAdv.LoanAdv",
          "owed": "FundApply.CurrAssetLoanAdv.CurrLiabilitiesProv", "other": "FundApply.MiscAdjust"}

    def ask(path: str, words: str) -> int:
        return n.ask(f"sheet.{path}", f"On 31 March 2026: {words}", f"PARTA_BS.{path}", group=SHEET, optional=True) or 0
    given = {part: {place: ask(f"{at[part]}.{place}", words) for place, words in lines} for part, lines in OWNED.items()}
    for part, lines in given.items():
        for place, amount in lines.items():
            _set(out, f"{at[part]}.{place}", amount)
    worn = ask("FundApply.FixedAsset.Depreciation", "depreciation so far on the fixed assets")

    def total(part: str, start: str) -> int:
        return sum(v for k, v in given[part].items() if k.startswith(start))
    own, secured, unsecured, advances = (total("funds", x) for x in ("PropFund", "LoanFunds.Secr", "LoanFunds.Unsecr", "Advances"))
    fixed, invested, current, lent, owed = total("fixed", "") - worn, total("invested", ""), total("current", ""), total("lent", ""), total("owed", "")
    net, lost = current + lent - owed, total("other", "")
    sums = {"FundSrc": {"PropFund": {"ResrNSurp": {"TotResrNSurp": given["funds"]["PropFund.ResrNSurp.OthResr"]}, "TotPropFund": own},
                        "LoanFunds": {"SecrLoan": {"RupeeLoan": {"TotRupeeLoan": secured}, "TotSecrLoan": secured}, "UnsecrLoan": {"TotUnSecrLoan": unsecured}, "TotLoanFund": secured + unsecured},
                        "Advances": {"TotalAdvances": advances}, "TotFundSrc": own + secured + unsecured + advances},
            "FundApply": {"FixedAsset": {"Depreciation": worn, "NetBlock": given["fixed"]["GrossBlock"] - worn, "TotFixedAsset": fixed},
                          "Investments": {"LongTermInv": {"TotLongTermInv": total("invested", "LongTerm")}, "TradeInv": {"TotTradeInv": total("invested", "Trade")}, "TotInvestments": invested},
                          "CurrAssetLoanAdv": {"CurrAsset": {"Inventories": {"TotInventries": total("current", "Inventories")}, "CashOrBankBal": {"TotCashOrBankBal": total("current", "CashOrBank")}, "TotCurrAsset": current},
                                               "LoanAdv": {"TotLoanAdv": lent}, "TotCurrAssetLoanAdv": current + lent,
                                               "CurrLiabilitiesProv": {"CurrLiabilities": {"TotCurrLiabilities": total("owed", "CurrLiabilities")}, "Provisions": {"TotProvisions": total("owed", "Provisions")}, "TotCurrLiabilitiesProvision": owed}, "NetCurrAsset": net},
                          "MiscAdjust": {"TotMiscAdjust": lost}, "TotFundApply": fixed + invested + net + lost}}
    if sums["FundSrc"]["TotFundSrc"] != sums["FundApply"]["TotFundApply"]:
        n.case.append(f"The balance sheet does not balance: capital and loans are Rs {sums['FundSrc']['TotFundSrc']}, and what they were used for is Rs {sums['FundApply']['TotFundApply']}")
    if not any(v for part in given.values() for v in part.values()):
        n.case.append("The balance sheet is empty: fill in its lines below")
    return put(out, sums)
