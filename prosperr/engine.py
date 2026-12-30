"""Public entry points of the engine (ITR-1 to ITR-4). Import from here; the maths is in the other modules.
Each input says which year it is for (`income_year`), and everything is worked out by the rules of that year: see years.py.
Each result says in `final`, `questions` and `doubts` what still has to be asked: see review/."""
from collections.abc import Callable

from . import original, revised, special, updated
from .common import pct, round10
from .itr2 import residence
from .itr2.models import Itr2Taxpayer
from .itr3.models import Itr3Taxpayer
from .itr4_models import Itr4Taxpayer
from .models import CommonFacts, RevisedReturn, SpecialReturn, Taxpayer, UpdatedReturn
from .review import review
from .sections import in_words_of_the_act
from .tax import age_during_year
from .years import in_year

__all__ = ["age_during_year", "compute_itr1", "compute_itr2", "compute_itr3", "compute_itr4", "compute_revised_return", "compute_special_return",
           "compute_updated_return", "pct", "residential_status", "round10"]


def _in_its_year(compute: Callable, t: CommonFacts, *details) -> dict:
    with in_year(t.income_year):
        return {"income_year": t.income_year, **in_words_of_the_act(review(compute(t, *details), t, *details))}


def compute_itr1(t: Taxpayer) -> dict:
    return _in_its_year(original.compute_itr1, t)


def compute_itr2(t: Itr2Taxpayer) -> dict:
    return _in_its_year(original.compute_itr2, t)


def compute_itr3(t: Itr3Taxpayer) -> dict:
    return _in_its_year(original.compute_itr3, t)


def compute_itr4(t: Itr4Taxpayer) -> dict:
    return _in_its_year(original.compute_itr4, t)


def compute_revised_return(t: CommonFacts, rev: RevisedReturn) -> dict:
    return _in_its_year(revised.compute_revised_return, t, rev)


def compute_special_return(t: CommonFacts, s: SpecialReturn) -> dict:
    return _in_its_year(special.compute_special_return, t, s)


def compute_updated_return(t: CommonFacts, upd: UpdatedReturn) -> dict:
    return _in_its_year(updated.compute_updated_return, t, upd)


def residential_status(stay: residence.Stay) -> dict:
    with in_year(stay.income_year):
        return {"income_year": stay.income_year, **in_words_of_the_act(residence.residential_status(stay))}
