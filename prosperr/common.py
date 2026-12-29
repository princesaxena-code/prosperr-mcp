"""Rules file, rounding and dates shared by every part of the engine."""
from datetime import date, timedelta
from fractions import Fraction
from math import floor

from .years import RULES


def pct(amount: int, percent: int) -> int:
    """Percentage of a non-negative amount, to the nearest rupee (half up)."""
    return (amount * percent + 50) // 100


def nearest(x: Fraction) -> int:
    """To the nearest rupee, half up."""
    return floor(x + Fraction(1, 2))


def round10(amount: int) -> int:
    """s.288A / 288B: nearest Rs 10, with 5 rounded up."""
    return (abs(amount) + 5) // 10 * 10 * (1 if amount >= 0 else -1)


def one_percent(base: int) -> int:
    """One month's interest, on the amount rounded down to Rs 100 (Rule 119A)."""
    return max(0, base) // 100


def to_date(text: str) -> date:
    return date.fromisoformat(text)


def check_in_year(name: str, d: date | None) -> None:
    """For the input models: a date outside the year belongs to another return."""
    if d and not to_date(RULES["fy_start"]) <= d <= to_date(RULES["fy_end"]):
        raise ValueError(f"{name} must fall in the year {in_words(RULES['fy_start'])} to {in_words(RULES['fy_end'])}")


def check_earlier(assessment_year: str) -> str:
    """For losses and credits brought forward: they can only come from a year before this one."""
    if int(assessment_year[:4]) >= year_number():
        raise ValueError(f"assessment year {assessment_year} is not before this return's own year")
    return assessment_year


def in_words(d: date | str) -> str:
    """A date as people write it, such as 1 Apr 2019."""
    d = to_date(d) if isinstance(d, str) else d
    return f"{d.day} {d:%b %Y}"


def year_in_words() -> str:
    """The months of the year, such as Apr 2025 to Mar 2026."""
    return f"{to_date(RULES['fy_start']):%b %Y} to {to_date(RULES['fy_end']):%b %Y}"


def after_the_year() -> str:
    """The first day after the year, such as 1 Apr 2026."""
    return in_words(to_date(RULES["fy_end"]) + timedelta(days=1))


def year_number() -> int:
    """The calendar year after the one the year starts in: earlier losses and credits count their age from it."""
    return to_date(RULES["fy_start"]).year + 1


def month_number(d: date) -> int:
    """Months on one running count, so that a period can cross into the next year."""
    return d.year * 12 + d.month


def tiered_fee(f: dict, total_income: int) -> int:
    return f["up_to_limit"] if total_income <= f["income_limit"] else f["above_limit"]
