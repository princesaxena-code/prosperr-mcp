"""Original or belated return."""
from .eligibility import eligibility_issues
from .itr2.models import Itr2Taxpayer
from .itr3.models import Itr3Taxpayer
from .itr4_models import Itr4Taxpayer
from .models import CommonFacts, Taxpayer
from .regime import both_regimes, refused


def _original(t: CommonFacts) -> dict:
    issues = eligibility_issues(t)
    return refused(issues) if issues else both_regimes(t)


def compute_itr1(t: Taxpayer) -> dict:
    return _original(t)


def compute_itr2(t: Itr2Taxpayer) -> dict:
    return _original(t)


def compute_itr3(t: Itr3Taxpayer) -> dict:
    return _original(t)


def compute_itr4(t: Itr4Taxpayer) -> dict:
    return _original(t)
