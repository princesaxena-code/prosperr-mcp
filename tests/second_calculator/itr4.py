"""ITR-4 of an individual worked out a second time: the presumed profit and the interest here, the rest as in the second calculator for ITR-1.
Nothing here is taken from the engine."""
from datetime import date
from fractions import Fraction as F

from tests.second_calculator import itr1
from tests.second_calculator.people import itr1_person

ONE_CRORE = 10000000


def person(rng, income_year: str) -> dict:
    p = itr1_person(rng, income_year)
    p["other_sources"]["dividend_by_period"] = None
    p["deductions"] |= {"section_80gga": 0, "section_80ccd1": 0}  # 80GGA is not for people with a business; 80CCD(1) depends on who pays it
    kind = rng.choice(["business", "profession", "carriages"])
    if kind == "business":
        turnover = rng.choice([rng.randrange(1, 2 * ONE_CRORE), 2 * ONE_CRORE, rng.randrange(2 * ONE_CRORE, 3 * ONE_CRORE)])
        cash = rng.randrange(turnover // (20 if turnover > 2 * ONE_CRORE else 2) + 1)
        given = dict(turnover=turnover, received_in_cash=cash, received_through_bank=rng.randrange(turnover - cash + 1))
        return p | {"presumptive": {"businesses": [dict(name="a", **given, declared_profit=_declared(rng, _least_44ad(given)))]}}
    if kind == "profession":
        receipts = rng.choice([rng.randrange(1, 5000000), 5000000, rng.randrange(5000000, 7500000)])
        given = dict(receipts=receipts, received_in_cash=rng.randrange(receipts // 20 + 1))
        return p | {"presumptive": {"professions": [dict(name="a", **given, declared_profit=_declared(rng, F(receipts, 2)))]}}
    return p | {"presumptive": {"goods_carriages": [
        dict(registration=str(i), gross_weight_kg=rng.choice([3000, 12000, 13000, 16200, 49000]), months_owned=rng.randrange(1, 13)) for i in range(rng.randrange(1, 11))]}}


def _declared(rng, least: F) -> int | None:
    return rng.choice([None, int(least) + 1 + rng.randrange(500000)])


def _least_44ad(b: dict) -> F:
    """6% of what came through a bank by the due date, 8% of the rest."""
    return F(b["received_through_bank"] * 6 + (b["turnover"] - b["received_through_bank"]) * 8, 100)


def profit(p: dict) -> F:
    x = p["presumptive"]
    for b in x.get("businesses", []):
        return F(b["declared_profit"] or _least_44ad(b))
    for b in x.get("professions", []):
        return F(b["declared_profit"] or F(b["receipts"], 2))
    return sum((F(max(7500, 1000 * F(v["gross_weight_kg"], 1000)) if v["gross_weight_kg"] > 12000 else 7500) * v["months_owned"] for v in x["goods_carriages"]), F(0))


def compute(p: dict, regime: str) -> dict | None:
    """None where this calculator cannot tell: above Rs 50 lakh, or a house loss larger than the income it can go against in 2026-27."""
    presumed, o = itr1.rupee(profit(p)), p["other_sources"]
    besides = itr1.salary(p, regime == "old") + sum(o[k] for k in ("savings_interest", "deposit_interest", "dividend", "other"))
    if p["income_year"] == "2026-27" and regime == "old" and itr1.house(p, True) < 0 and besides < 200000:
        return None  # s.58 of the new Act: no loss can be set off against presumed profit
    if p["income_year"] == "2026-27" and regime == "old":  # so what is left beside that profit is the most interest there can be for 80TTA and 80TTB
        pension = o["family_pension"] - min(itr1.rupee(F(o["family_pension"], 3)), 15000)
        p = p | {"interest_left": max(0, besides + pension + max(-200000, min(0, itr1.house(p, True))))}
    r = itr1.compute(p | {"other_sources": o | {"other": o["other"] + presumed}}, regime)
    if "net_tax" not in r:
        return None
    return {line: amount for line, amount in r.items() if not line.startswith("interest")} | _interest(p, regime, r)


def _interest(p: dict, regime: str, r: dict) -> dict:
    """The return is due on 31 August. s.44AD and 44ADA: all advance tax by 15 March; the others in four instalments. A business owes it at any age."""
    year = itr1.YEARS[p["income_year"]]
    due_date, march, filed = date(year["end"].year, 8, 31), year["days"][3], p["filing_date"]  # `days`: moved to Monday after a Sunday
    paid = sum(x["amount"] for x in p["advance_tax"])
    due = max(0, r["net_tax"] - p["tds_tcs"])
    liable, out = due >= 10000, {}
    if "goods_carriages" not in p["presumptive"]:
        by_march = sum(x["amount"] for x in p["advance_tax"] if x["paid_on"] <= march)
        out["interest_234C"] = max(0, due - by_march) // 100 if liable else 0
    late = filed > due_date
    out["interest_234A"] = None if p["self_assessment_tax"] else max(0, due - paid) // 100 * (filed.month - 8) if late else 0
    out["interest_234B"] = None if p["self_assessment_tax"] else max(0, due - paid) // 100 * (filed.month - 3) if liable and paid * 10 < due * 9 else 0
    return {k: v for k, v in out.items() if v is not None}
