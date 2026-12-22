"""Shared by the test files."""
from prosperr.engine import compute_itr1
from prosperr.models import Taxpayer


def tp(gross=0, salary=None, **kw):
    """A taxpayer with one salary; anything else can be overridden."""
    base = {"date_of_birth": "1990-06-15", "filing_date": "2026-07-20",
            "salaries": [{"gross_salary": gross, **(salary or {})}]}
    return Taxpayer(**{**base, **kw})


def new(t): return compute_itr1(t)["new_regime"]
def old(t): return compute_itr1(t)["old_regime"]
