"""Shared by the test files."""
from prosperr.engine import compute_itr1, compute_itr2
from prosperr.itr2.models import Itr2Taxpayer
from prosperr.models import Taxpayer


def tp(gross=0, salary=None, form=Taxpayer, **kw):
    """A taxpayer with one salary; anything else can be overridden."""
    base = {"date_of_birth": "1990-06-15", "filing_date": "2026-07-20",
            "salaries": [{"gross_salary": gross, **(salary or {})}]}
    return form(**{**base, **kw})


def tp2(gross=0, salary=None, **kw):
    """The same for ITR-2."""
    return tp(gross, salary, Itr2Taxpayer, **kw)


def new(t): return compute_itr1(t)["new_regime"]
def old(t): return compute_itr1(t)["old_regime"]
def new2(t): return compute_itr2(t)["new_regime"]
def old2(t): return compute_itr2(t)["old_regime"]
