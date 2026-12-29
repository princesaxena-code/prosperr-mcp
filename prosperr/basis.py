"""Results follow the Act. The department's portal works a few figures out differently (rule_checker/results/2025-26/FINDINGS.md), so the same code can also
run as on the portal: for the warning in act_differences.py, and to compare the engine with the department's utilities."""
from collections.abc import Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from fractions import Fraction

from .common import nearest

_PORTAL: ContextVar[bool] = ContextVar("as_on_portal", default=False)


def on_portal() -> bool:
    return _PORTAL.get()


@contextmanager
def as_on_portal() -> Iterator[None]:
    token = _PORTAL.set(True)
    try:
        yield
    finally:
        _PORTAL.reset(token)


def rupees(tax):
    """The portal rounds every line of tax to the rupee. By the Act paise stay until the final amount (s.288B)."""
    return nearest(tax) if on_portal() else tax


def percent_of(amount, percent: int):
    return rupees(Fraction(amount * percent) / 100)


def shown(x):
    """A result with every amount in whole rupees, for display."""
    if isinstance(x, dict):
        return {k: shown(v) for k, v in x.items()}
    if isinstance(x, list):
        return [shown(v) for v in x]
    return nearest(x) if isinstance(x, Fraction) else x
