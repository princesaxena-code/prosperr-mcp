"""Original or belated return."""
from .eligibility import eligibility_issues
from .models import Taxpayer
from .regime import both_regimes, refused


def compute_itr1(t: Taxpayer) -> dict:
    issues = eligibility_issues(t)
    return refused(issues) if issues else both_regimes(t)
