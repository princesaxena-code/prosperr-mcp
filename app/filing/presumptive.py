"""Presumptive income, s.44AD, 44ADA and 44AE. ITR-4 has it in Schedule BP; ITR-3 has the same facts in its profit and loss account."""
from typing import NamedTuple

from prosperr.business.presumptive import least_profit_44ad, least_profit_44ada, least_profit_44ae
from prosperr.business.presumptive_models import GoodsCarriage, Presumptive

from .needs import Needs

GROUP = "Business"


class Turnover(NamedTuple):
    """s.44AD, all businesses together. The two parts of the income stand on lines of their own."""
    total: int
    bank: int
    cash: int
    other: int
    at_6: int
    at_8: int


class Fees(NamedTuple):
    total: int
    bank: int | None
    cash: int
    other: int | None
    income: int


def turnover(n: Needs, p: Presumptive) -> Turnover | None:
    if not p.businesses:
        return None
    total, bank, cash = (sum(getattr(b, name) for b in p.businesses) for name in ("turnover", "received_through_bank", "received_in_cash"))
    income = sum(max(least_profit_44ad(b.turnover, b.received_through_bank), b.declared_profit or 0) for b in p.businesses)
    if income > total:
        n.cannot.append("A profit u/s 44AD above the turnover (portal rule 8)")
    at_8 = min(total - bank, income - least_profit_44ad(bank, bank))  # what was declared above the least goes to the line that has room for it
    return Turnover(total, bank, cash, total - bank - cash, income - at_8, at_8)


def fees(n: Needs, p: Presumptive, at: str) -> Fees | None:
    if not p.professions:
        return None
    total, cash = sum(x.receipts for x in p.professions), sum(x.received_in_cash for x in p.professions)
    income = sum(max(least_profit_44ada(x.receipts), x.declared_profit or 0) for x in p.professions)
    if income > total:
        n.cannot.append("A profit u/s 44ADA above the receipts (portal rule 13)")
    bank = n.ask("bp.fees_bank", f"Professional receipts of Rs {total}, Rs {cash} of them in cash: how much came through a bank or another electronic way by the due date?", at, hint=total - cash, group=GROUP)
    if bank is not None and bank + cash > total:
        n.case.append("Professional receipts: what came through a bank and in cash is more than the total")
    return Fees(total, bank, cash, None if bank is None else total - bank - cash, income)


def codes(n: Needs, items: list, kind: str, what: str, at: str, code: str) -> list[dict]:
    """Each business with the department's code for its trade. `at` ends where the rows stand."""
    return [{"NameOfBusiness": n.ask(f"bp.{kind}.{i}.name", f"{what} {i + 1}: trade name", f"{at}.NameOfBusiness", hint=x.name[:75], group=GROUP),
             code: n.ask(f"bp.{kind}.{i}.code", f"{what} {i + 1} ({x.name}): code of the trade", f"{at}.{code}", group=GROUP)} for i, x in enumerate(items)]


def vehicles(n: Needs, items: list[GoodsCarriage], at: str) -> list[dict]:
    out = []
    for i, v in enumerate(items):
        def ask(key: str, label: str, place: str, hint=None, i=i, v=v):
            return n.ask(f"bp.vehicle.{i}.{key}", f"Goods vehicle {i + 1} ({v.registration}): {label}", f"{at}.{place}", hint=hint, group=GROUP)
        if v.gross_weight_kg > 12000 and v.gross_weight_kg % 1000:
            n.case.append(f"Goods vehicle {v.registration}: the portal takes the weight in whole tonnes and works the income out from it. Enter it so in the case")
        out.append({"RegNumberGoodsCarriage": ask("number", "registration number", "RegNumberGoodsCarriage", v.registration), "OwnedLeasedHiredFlag": ask("held", "owned, leased or hired?", "OwnedLeasedHiredFlag"),
                    "TonnageCapacity": -(-v.gross_weight_kg // 1000), "HoldingPeriod": v.months_owned, "PresumptiveIncome": max(least_profit_44ae(v), v.declared_profit or 0)})
    marks = [x["RegNumberGoodsCarriage"] for x in out]
    if None not in marks and len(set(marks)) < len(marks):
        n.case.append("Two goods vehicles have the same registration number (portal rule 213)")
    if sum(v.months_owned for v in items) > 120:
        n.cannot.append("Goods vehicles held for more than 120 months in all (portal rule 141)")
    return out
