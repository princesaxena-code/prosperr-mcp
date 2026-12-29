"""Moves an invented taxpayer of 2025-26 one year on, so that both years can be compared where the law did not change."""
from datetime import date

MOVED = {"filing_date", "paid_on", "sold_on", "date_of_birth", "bought_on", "previous_owner_bought_on", "spent_on"}
CUT_OFFS = [date(2001, 4, 1), date(2018, 2, 1), date(2023, 4, 1), date(2024, 7, 23)]  # a purchase that crosses one falls under another rule


def _later(day: date) -> date:
    return date(day.year + 1, 2, 28) if (day.month, day.day) == (2, 29) else day.replace(year=day.year + 1)


def move(x, name: str = ""):
    """Plain values, each date a year on. Dates of loans stay: the law names those."""
    if isinstance(x, dict):
        return {k: move(v, k) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [move(v, name) for v in x]
    if name == "assessment_year":
        return f"{int(x[:4]) + 1}-{int(x[5:]) + 1:02d}"
    return _later(x) if name in MOVED and isinstance(x, date) else x


def _same_rules(sale: dict) -> bool:
    crosses = any(day < cut <= _later(day) for day in (sale["bought_on"], sale["previous_owner_bought_on"]) if day for cut in CUT_OFFS)
    return not crosses and sale["kind"] != "land_or_building" and (sale["bought_on"].month, sale["bought_on"].day) != (2, 29)  # land: the index differs


def both_years(t) -> tuple:
    """The taxpayer without anything the new Act taxes in another way, and the same one a year later."""
    d = t.model_dump()
    d["salaries"] = [s | dict(entertainment_allowance=0) for s in d["salaries"]]
    d["advance_tax"] = [p for p in d["advance_tax"] if (p["paid_on"].month, p["paid_on"].day) not in ((6, 16), (3, 16))]  # on time only when the 15th was a Sunday
    d["deductions"]["section_80dd_spent"] = 125000  # a flat sum before, the amount spent now
    if "minimum_tax_credits" in d:
        d["minimum_tax_credits"] = []  # the new Act lets the new regime use them too
    if "sales" in d:
        d["sales"] = [s for s in d["sales"] if _same_rules(s)]
        sources = d["other_sources"]
        sources["flat_rate_income"] = [x for x in sources["flat_rate_income"] if x["kind"] != "unexplained"]
    return type(t)(**d), type(t)(**(move(d) | {"income_year": "2026-27"}))
