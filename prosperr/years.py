"""The year whose income is being taxed. Each year has its own rules file, and one return is worked out by one year's rules only.

A year is named by when the income was earned: "2025-26" is the assessment year 2026-27 of the 1961 Act, and "2026-27" is the tax year
2026-27 of the 2025 Act. Their official names look the same, so they are never used to choose a year."""
import json
from collections.abc import Iterator, MutableMapping
from contextlib import contextmanager
from contextvars import ContextVar
from functools import lru_cache
from pathlib import Path

FILES = {"2025-26": "ay_2026_27.json", "2026-27": "ty_2026_27.json"}
FIRST = "2025-26"
_YEAR: ContextVar[str] = ContextVar("income_year", default=FIRST)


def current_year() -> str:
    return _YEAR.get()


@contextmanager
def in_year(income_year: str) -> Iterator[None]:
    token = _YEAR.set(income_year)
    try:
        yield
    finally:
        _YEAR.reset(token)


@lru_cache
def _read(income_year: str) -> dict:
    return json.loads((Path(__file__).parent / "rules" / FILES[income_year]).read_text())


class _RulesOfTheYear(MutableMapping):
    """Reads like the rules file of the current year. Do not keep a part of it in a constant: that would fix the year."""

    def __getitem__(self, name):
        return _read(current_year())[name]

    def __setitem__(self, name, value):
        _read(current_year())[name] = value

    def __delitem__(self, name):
        del _read(current_year())[name]

    def __iter__(self):
        return iter(_read(current_year()))

    def __len__(self):
        return len(_read(current_year()))


RULES = _RulesOfTheYear()


def official_name() -> dict:
    """How the law names the year of a result: {"assessment_year": ...} under the 1961 Act, {"tax_year": ...} under the 2025 Act."""
    return dict(RULES["official_name"])
