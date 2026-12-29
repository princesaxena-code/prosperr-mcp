"""The five periods of the year that s.234C looks at for income that cannot be foreseen."""
from datetime import date

from ..common import RULES, to_date

Periods = tuple[int, int, int, int, int]
NONE: Periods = (0, 0, 0, 0, 0)


def in_period(amount: int, on: date | None) -> Periods:
    """An amount placed in the period of its date. Without a date it counts from the start of the year."""
    period = sum(on > to_date(end) for end in RULES["advance_tax"]["income_counted_until"]) if on else 0
    return tuple(amount if i == period else 0 for i in range(5))


def add(*parts: Periods) -> Periods:
    return tuple(map(sum, zip(NONE, *parts)))


def arisen_by(final: int, parts: Periods, instalment: int) -> int:
    """How much of `final`, the taxable amount for the year, had arisen by an instalment date."""
    return min(final, max(0, sum(parts[:instalment + 1])))
