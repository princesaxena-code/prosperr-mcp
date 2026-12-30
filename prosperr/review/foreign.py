"""Foreign income on which relief is claimed, but which does not seem to be in the return."""
from collections.abc import Iterator

from .case import Ask, Case, rupees


def doubts(case: Case) -> Iterator[Ask]:
    if not case.is_itr2 or case.t.residence != "resident":
        return
    r = case.regimes[0]
    gains = r["capital_gains"]["by_rate"]
    slab = r["other_sources"]["income_from_other_sources"] + max(0, r["income_from_house_property"]) + max(0, gains.get("short_term_slab", 0))
    slab += max(0, r.get("business", {}).get("ordinary_profit_or_loss", 0))
    for kind in dict.fromkeys(f.kind for f in case.t.foreign_income):
        foreign = sum(f.income for f in case.t.foreign_income if f.kind == kind)
        if kind == "slab" and foreign > slab:
            yield Ask("foreign_income_missing", f"Is the foreign income of {rupees(foreign)} also entered as salary, interest, dividend or other income?",
                      "Relief was given for the tax paid abroad, but the income entered apart from salary is less than this. Income must be in the return to get relief",
                      ["foreign_income", "salaries", "other_sources"])
        elif kind != "slab" and foreign > gains.get(kind, 0):
            yield Ask(f"foreign_gain_missing:{kind}", f"Is the foreign gain of {rupees(foreign)} also entered as a sale?",
                      "Relief was given for the tax paid abroad, but the gains entered at this rate are less than this", ["foreign_income", "sales"])
