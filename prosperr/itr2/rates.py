"""Special rates, read from the rules file."""
from fractions import Fraction

from ..common import RULES
from .tax import Special

RATES = {name: rule for name, rule in RULES["special_rates"].items() if name != "_note"}


def percent(name: str) -> Fraction:
    return Fraction(str(RATES[name]["percent"]))


def special(name: str, amount: int, regime: str, treaty_rate: Fraction | None = None) -> Special:
    if treaty_rate is not None:
        return Special(name, amount, treaty_rate, treaty=True)
    rule = RATES[name]
    return Special(name, amount, percent(name), regime in rule.get("capped", ()), rule.get("exemption_turn", 0),
                   rule.get("free", 0), rule.get("fixed_surcharge", 0))
