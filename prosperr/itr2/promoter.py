"""Extra tax of a promoter on a buy-back from April 2026: s.69(2) of the new Act.

The Act names no order for losses and does not say what happens to gains with no tax on them. Taken here, on the safe side: the extra tax is on the
promoter's gain as far as any gain of that kind is left after losses, without taking off the Rs 1.25 lakh or an unused basic exemption.
With a tax treaty, the person may use the treaty or the Act, whichever is better (s.159(4)): the Act's side is its rate and the extra tax together.
Under the Portuguese Civil Code the gain is divided equally and the rest of the Act applies to each half (s.10(b) and (c)): so does the extra tax."""
from fractions import Fraction

from ..basis import rupees
from ..common import RULES
from .tax import Special

PREFIX = "promoter_extra_"


def percent_for(pool: str) -> Fraction:
    return Fraction(str((RULES["promoter_buyback_extra_percent"] or {}).get(pool, 0)))


def extra_tax(promoter_gains: dict[str, int], left: dict[str, int]) -> list[Special]:
    """One line for each rate, with tax and no income of its own. `left` is the gain of each pool after losses."""
    lines = []
    for pool, rate in (RULES["promoter_buyback_extra_percent"] or {}).items():
        gain = min(promoter_gains.get(pool, 0), left.get(pool, 0))
        if gain > 0:
            lines.append(Special(PREFIX + pool, 0, Fraction(0), capped=True, tax=rupees(gain * Fraction(str(rate)) / 100)))
    return lines
