"""The five periods of the year that s.234C looks at for income that cannot be foreseen."""
from datetime import date

ENDS = (date(2025, 6, 15), date(2025, 9, 15), date(2025, 12, 15), date(2026, 3, 15))
Periods = tuple[int, int, int, int, int]
NONE: Periods = (0, 0, 0, 0, 0)


def in_period(amount: int, on: date | None) -> Periods:
    """An amount placed in the period of its date. Without a date it counts from the start of the year."""
    period = sum(on > end for end in ENDS) if on else 0
    return tuple(amount if i == period else 0 for i in range(5))


def add(*parts: Periods) -> Periods:
    return tuple(map(sum, zip(NONE, *parts)))


def arisen_by(final: int, parts: Periods, instalment: int) -> int:
    """How much of `final`, the taxable amount for the year, had arisen by an instalment date."""
    return min(final, max(0, sum(parts[:instalment + 1])))
