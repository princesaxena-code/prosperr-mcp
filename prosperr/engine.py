"""Public entry points of the engine (ITR-1 and ITR-2) for AY 2026-27. Import from here; the maths is in the other modules.
Each result says in `final`, `questions` and `doubts` what still has to be asked: see review/."""
from . import original, revised, special, updated
from .common import pct, round10
from .comparison import compare_with_winman
from .itr2.models import Itr2Taxpayer
from .itr2.residence import residential_status
from .models import CommonFacts, RevisedReturn, SpecialReturn, Taxpayer, UpdatedReturn
from .review import review
from .tax import age_during_year

__all__ = ["age_during_year", "compare_with_winman", "compute_itr1", "compute_itr2", "compute_revised_return", "compute_special_return",
           "compute_updated_return", "pct", "residential_status", "round10"]


def compute_itr1(t: Taxpayer) -> dict:
    return review(original.compute_itr1(t), t)


def compute_itr2(t: Itr2Taxpayer) -> dict:
    return review(original.compute_itr2(t), t)


def compute_revised_return(t: CommonFacts, rev: RevisedReturn) -> dict:
    return review(revised.compute_revised_return(t, rev), t, rev)


def compute_special_return(t: CommonFacts, s: SpecialReturn) -> dict:
    return review(special.compute_special_return(t, s), t, s)


def compute_updated_return(t: CommonFacts, upd: UpdatedReturn) -> dict:
    return review(updated.compute_updated_return(t, upd), t, upd)
