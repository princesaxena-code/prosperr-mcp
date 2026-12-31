"""Form 10-IEA in the return: with business income the old regime is chosen there, and not in the return itself (s.115BAC(6))."""
from prosperr.business.regime_option import RegimeOption

from .needs import Needs

GROUP = "Form 10-IEA"
MUST_FILE_ABOVE = {"1": 6000000, "2": 1000000}  # Rule 12AB: a business's turnover, a profession's receipts. The keys are the form's codes


def option(n: Needs, o: RegimeOption, regime: str, due: str, at: str) -> dict:
    """The form's answers. `at` is where the filing status stands; both forms use the same names below it."""
    def ask(key: str, label: str, place: str, have=None, **more):
        return n.ask(f"10iea.{key}", label, f"{at}.{place}", have, group=GROUP, **more)

    def filed(key: str, what: str, date_place: str, number_place: str, on) -> dict:
        day = ask(f"{key}_date", f"{what}: date it was filed", date_place, on)
        if day and not "2026-04-01" <= day <= due:
            n.case.append(f"{what}: it has to be filed from 1 April 2026 to {due}")
        return {date_place: day, number_place: ask(f"{key}_number", f"{what}: acknowledgement number", number_place)}
    if not o.old_regime_chosen_earlier:
        out = {"Form10IEAEarlierAYOldRegime": "N", "F10IEACurrAYOldRegime": "Y" if regime == "old" else "N"}
        return out | (filed("old", "Form 10-IEA choosing the old regime", "F10IEADateCurrAYOldTax", "F10IEAAckNoCurrAYOldTax", o.filed_on) if regime == "old" else {})
    out = {"Form10IEAEarlierAYOldRegime": "Y", "Form10IEAAssYear": ask("year", "Form 10-IEA choosing the old regime: for which assessment year was it filed?", "Form10IEAAssYear"),
           "Form10IEAEarlierAYAckOldRegime": ask("earlier_number", "Form 10-IEA choosing the old regime: acknowledgement number", "Form10IEAEarlierAYAckOldRegime"),
           "F10IEAEarlierAYNewRegime": "Y" if o.withdrawn_earlier else "N"}
    if o.withdrawn_earlier:
        return out | {"AssYrF10IEANewTaxReg": "2025-26", "Form10IEAEarlierAYAckNewRegime": ask("back_number", "Form 10-IEA going back to the new regime: acknowledgement number", "Form10IEAEarlierAYAckNewRegime")}
    out["F10IEACurrAYNewRegime"] = "Y" if o.withdrawn_on else "N"
    return out | (filed("back", "Form 10-IEA going back to the new regime", "F10IEADateCurrAYNewTax", "F10IEAAckNoCurrAYNewTax", o.withdrawn_on) if o.withdrawn_on else {})


def large_receipts(turnover: int, professional: int) -> list[dict]:
    """Receipts that make a return compulsory at any income: s.139(1), seventh proviso, clause (iv), Rule 12AB."""
    return [{"clauseiv7provisio139iNature": code, "clauseiv7provisio139iAmount": amount}
            for code, amount in (("1", turnover), ("2", professional)) if amount > MUST_FILE_ABOVE[code]]
