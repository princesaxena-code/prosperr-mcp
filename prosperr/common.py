"""Rules file, rounding and dates shared by every part of the engine."""
import json
from datetime import date
from fractions import Fraction
from math import floor
from pathlib import Path

RULES = json.loads((Path(__file__).parent / "rules" / "ay_2026_27.json").read_text())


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
    """For the input models: a date outside 1 Apr 2025 to 31 Mar 2026 belongs to another return."""
    if d and not to_date(RULES["fy_start"]) <= d <= to_date(RULES["fy_end"]):
        raise ValueError(f"{name} must fall in the year {in_words(RULES['fy_start'])} to {in_words(RULES['fy_end'])}")


def in_words(d: date | str) -> str:
    """A date as people write it, such as 1 Apr 2019."""
    d = to_date(d) if isinstance(d, str) else d
    return f"{d.day} {d:%b %Y}"


def month_number(d: date) -> int:
    """Months on one running count, so that a period can cross into the next year."""
    return d.year * 12 + d.month


def tiered_fee(f: dict, total_income: int) -> int:
    return f["up_to_limit"] if total_income <= f["income_limit"] else f["above_limit"]
