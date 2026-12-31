"""Which ITR form, by Rule 12(1) of the 1962 Rules, and from tax year 2026-27 by Rule 164 of the 2026 Rules, which draws the same lines. Business income is looked at first."""
from typing import NamedTuple

from ..engine import RULES


class Choice(NamedTuple):
    form: str
    reasons: list[str]


def _not_simple(a: dict) -> list[str]:
    """What rules out ITR-1, and by the same words ITR-4: Rule 12(1)(a) and (ca)."""
    farm = RULES["agricultural_income_limit"]
    checks = [
        (a.get("residence") != "resident", "Not an ordinary resident of India"),
        (a.get("foreign"), "Assets or income abroad"),
        (a.get("director"), "Director of a company"),
        (a.get("unlisted"), "Held unlisted shares"),
        (a.get("sold") == "other", "Capital gains or losses beyond tax-free gains on listed shares"),
        (a.get("sold") == "only_112a" and (a.get("gain_112a") or 0) > RULES["ltcg_112a_limit"], "Gain on listed shares above ₹1.25 lakh"),
        (a.get("crypto"), "Crypto sold"),
        (a.get("many_houses"), "More than two houses"),
        (a.get("losses"), "A loss from an earlier year or this year"),
        ((a.get("farm") or 0) > farm, "Farm income above ₹5,000"),
        (a.get("special"), "Winnings taxed at a special rate"),
        (a.get("rare"), "Income or tax that only a longer form covers"),
    ]
    return [text for applies, text in checks if applies]


def choose(answers: dict, engine_reasons: list[str] | None = None) -> Choice:
    """`engine_reasons` is why the engine refused ITR-1 or ITR-4 after computing, such as total income above Rs 50 lakh."""
    reasons = _not_simple(answers) + (engine_reasons or [])
    if answers.get("fno"):
        return Choice("ITR-3", ["Futures, options or intraday trading is business income"])
    if answers.get("business"):
        if not answers.get("presumptive"):
            return Choice("ITR-3", ["Business or professional income, with the actual profit declared and not a fixed share of receipts"])
        if answers.get("other_business"):
            return Choice("ITR-3", ["Business income besides the presumptive one, such as a share in a firm"])
        if reasons:
            return Choice("ITR-3", ["Presumptive income, but ITR-4 is ruled out", *reasons])
        return Choice("ITR-4", ["Only presumptive business or professional income, and within ITR-4's limits if total income is up to ₹50 lakh"])
    if reasons:
        return Choice("ITR-2", ["No business income", *reasons])
    return Choice("ITR-1", ["Resident with salary, house or interest income, and nothing that needs a longer form"])
