"""Schedule OS of ITR-2: income from other sources."""
from prosperr.itr2.models import Itr2Taxpayer
from prosperr.itr2.periods import NONE, add, arisen_by, in_period
from prosperr.itr2.sources import taxable_gifts

from .dates import quarters
from .needs import Needs, put

GROUP = "Other income"
PLACED = ("lottery", "online_games")  # income at a flat rate that has a place here so far


def spread(final: int, periods: tuple) -> dict:
    """`final` over the five periods, in the order in which it arose. The parts add up to it exactly, and none is negative: a loss later in the year takes from what arose before it."""
    until = [arisen_by(final, periods, i) for i in range(4)] + [final]
    until = [min(until[i:]) for i in range(5)]
    return {"DateRange": quarters([b - a for a, b in zip([0, *until], until)])}


def schedule_os(n: Needs, t: Itr2Taxpayer, r: dict) -> dict:
    o, s = t.other_sources, r["other_sources"]
    if o.compensation_interest or o.provident_fund_withdrawn_early or t.retirement_accounts_abroad.income_accrued or t.retirement_accounts_abroad.withdrawn:
        n.cannot.append("Interest on compensation for land, a provident fund withdrawn early, and retirement accounts abroad")
    if any(x.kind not in PLACED for x in o.flat_rate_income):
        n.cannot.append("Income at special rates other than winnings from lotteries and online games")
    gifts = {name: taxable_gifts(chosen) for name, chosen in (
        ("Aggrtvaluewithoutcons562x", [g for g in o.gifts if g.kind == "money"]),
        ("Immovpropwithoutcons562x", [g for g in o.gifts if g.kind == "land_or_building" and not g.paid]), ("Immovpropinadeqcons562x", [g for g in o.gifts if g.kind == "land_or_building" and g.paid]),
        ("Anyotherpropwithoutcons562x", [g for g in o.gifts if g.kind == "other_property" and not g.paid]), ("Anyotherpropinadeqcons562x", [g for g in o.gifts if g.kind == "other_property" and g.paid]))}
    flat = {kind: [x for x in o.flat_rate_income if x.kind == kind] for kind in PLACED}
    special = {kind: sum(x.amount for x in rows) for kind, rows in flat.items()}
    buyback, trust, insurance = (s.get(name, 0) for name in ("buyback_dividend", "trust_repayments", "insurance_payouts"))
    other = [{"OthNatOfInc": n.ask(f"{key}.text", f"Other income of Rs {amount or o.other}: describe it", "ScheduleOS.IncOthThanOwnRaceHorse.OthersInc.OthersIncDtls.OthNatOfInc", group=GROUP), "OthAmount": amount}
             for key, amount in (n.rows("other", f"Other income of Rs {o.other}", o.other, GROUP) if o.other else [])]
    interest, rent = o.savings_interest + o.deposit_interest, o.machinery_rent
    more = o.family_pension + trust + insurance + o.other
    gross = o.dividend + buyback + interest + rent + sum(gifts.values()) + more
    allowed, pension = s["interest_on_loan_for_dividend"], s["family_pension_deduction"]
    expenses = o.other_expenses + o.machinery_rent_expenses
    net, horses = gross - expenses - allowed - pension, r["race_horses"]
    main = {
        "GrossIncChrgblTaxAtAppRate": gross, "DividendGross": o.dividend + buyback, "DividendOthThan22e": o.dividend, "Dividend22f": buyback, "InterestGross": interest, "IntrstFrmSavingBank": o.savings_interest,
        "IntrstFrmTermDeposit": o.deposit_interest, "RentFromMachPlantBldgs": rent, "Tot562x": sum(gifts.values()), **gifts, "FamilyPension": o.family_pension, "AnyOtherIncome": more,
        "SumRecdPrYrBusTRU562xii": trust, "SumRecdPrYrLifIns562xiii": insurance, "OthersInc": {"OthersIncDtls": other}, "IncChargeableSpecialRates": sum(special.values()), "LtryPzzlChrgblUs115BB": special["lottery"],
        "IncChrgblUs115BBJ": special["online_games"], "Deductions": {"Expenses": expenses, "UsrIntExp57": o.interest_paid_to_earn_dividend, "IntExp57": allowed, "DeductionUs57iia": pension, "TotDeductions": expenses + allowed + pension},
        "BalanceNoRaceHorse": net}
    own = o.race_horse_receipts or o.race_horse_expenses
    received = tuple(o.dividend_by_period) if o.dividend_by_period else in_period(o.dividend, None)
    bought_back = add(NONE, *(in_period(x.sale_price, x.sold_on) for x in t.sales if x.bought_back))

    def won(kind: str) -> dict:
        return spread(special[kind], add(NONE, *(in_period(x.amount, x.received_on) for x in flat[kind])))
    return put(n.form.empty("ScheduleOS"), {
        "IncOthThanOwnRaceHorse": put(n.form.empty("ScheduleOS.IncOthThanOwnRaceHorse"), main), "TotOthSrcNoRaceHorse": sum(special.values()) + max(0, net),
        "IncFromOwnHorse": {"Receipts": o.race_horse_receipts, "DeductSec57": o.race_horse_expenses, "BalanceOwnRaceHorse": horses} if own else None,
        "IncChargeable": sum(special.values()) + max(0, net) + max(0, horses), "IncFrmLottery": won("lottery"), "IncFrmOnGames": won("online_games"),
        "DividendIncUs115BBDA": spread(o.dividend - allowed, received), "DividendIncUs115BBDAaiii": spread(buyback, bought_back)})
