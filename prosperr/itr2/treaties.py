"""Tax treaties of non-residents (s.90, 90A): when a treaty's rate can be used, and whether it is worth using."""
from fractions import Fraction
from itertools import product
from typing import Iterator

from .models import Itr2Taxpayer
from .sale_models import Treaty
from .source_models import TreatyIncome

MOST_TO_COMBINE = 4  # above this, the incomes are all taken at treaty rates or all at slab rates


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


def ordinary_rate(x: TreatyIncome, resident: bool, warnings: list) -> Fraction | None:
    """The treaty's rate for income that the Act taxes at slab rates; None if it stays at slab rates."""
    return treaty_rate(x.treaty, Fraction(100), resident, warnings)


def treaty_choices(t: Itr2Taxpayer) -> Iterator[Itr2Taxpayer]:
    """The taxpayer with each ordinary income under a treaty taken at the treaty's rate or at slab rates (s.90(2))."""
    items = t.other_sources.treaty_income
    if len(items) <= MOST_TO_COMBINE:
        choices = product((True, False), repeat=len(items))
    else:
        choices = ((use,) * len(items) for use in (True, False))
    for choice in choices:
        chosen = [x if use else x.model_copy(update={"treaty": None}) for x, use in zip(items, choice)]
        yield t.model_copy(update={"other_sources": t.other_sources.model_copy(update={"treaty_income": chosen})})
