"""Special rates, read from the rules file."""
from fractions import Fraction

from ..common import RULES
from .sale_models import Treaty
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


def treaty_rate(treaty: Treaty | None, act_percent: Fraction, resident: bool, warnings: list) -> Fraction | None:
    """The treaty's rate if the taxpayer can use it and it is lower than the Act's (s.90(2) and (4))."""
    if not treaty:
        return None
    if resident:
        warnings.append("Treaty rate not used: it is for non-residents. For foreign income, enter foreign_income instead")
    elif not treaty.has_residency_certificate:
        warnings.append("Treaty rate not used: a tax residency certificate is needed (s.90(4))")
    elif Fraction(str(treaty.rate_percent)) < act_percent:
        return Fraction(str(treaty.rate_percent))
    return None
