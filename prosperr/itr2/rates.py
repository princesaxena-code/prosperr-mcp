"""Special rates, read from the rules file."""
from fractions import Fraction

from ..common import RULES
from .tax import Special

def has_rate(name: str) -> bool:
    return name in RULES["special_rates"]


def percent(name: str) -> Fraction:
    return Fraction(str(RULES["special_rates"][name]["percent"]))


def special(name: str, amount: int, regime: str, treaty_rate: Fraction | None = None) -> Special:
    if treaty_rate is not None:
        return Special(name, amount, treaty_rate, treaty=True)
    rule = RULES["special_rates"][name]
    return Special(name, amount, percent(name), regime in rule.get("capped", ()), rule.get("exemption_turn", 0),
                   rule.get("free", 0), rule.get("fixed_surcharge", 0))
