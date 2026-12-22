"""Public entry points of the engine (ITR-1 and ITR-2) for AY 2026-27. Import from here; the maths is in the other modules."""
from .common import pct, round10
from .comparison import compare_with_winman
from .itr2.residence import residential_status
from .original import compute_itr1, compute_itr2
from .revised import compute_revised_return
from .special import compute_special_return
from .tax import age_during_year
from .updated import compute_updated_return

__all__ = ["age_during_year", "compare_with_winman", "compute_itr1", "compute_itr2", "compute_revised_return", "compute_special_return",
           "compute_updated_return", "pct", "residential_status", "round10"]
