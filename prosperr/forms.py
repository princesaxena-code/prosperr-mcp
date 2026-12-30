"""The return forms the engine knows. Everything after net tax (interest, revised returns, ITR-U) is shared by them."""
from collections.abc import Callable
from datetime import date
from typing import NamedTuple

from . import itr1, itr4
from .business.regime_option import regime_refusal
from .common import RULES, in_words
from .itr2 import compute as itr2
from .itr2.models import Itr2Taxpayer
from .itr3 import compute as itr3
from .itr3.models import Itr3Taxpayer
from .itr4_models import Itr4Taxpayer
from .models import CommonFacts


def _chosen_in_the_return(t: CommonFacts, regime: str, due: date, warnings: list) -> str | None:
    """Without business income the old regime is opted for in the return itself (s.115BAC(6)(ii))."""
    if regime == "old" and t.filing_date > due:
        return f"Old regime is not available in a belated return (it must be opted for by {in_words(due)})"
    return None


def _chosen_by_form(t: Itr3Taxpayer | Itr4Taxpayer, regime: str, due: date, warnings: list) -> str | None:
    if t.status == "firm":
        return "A firm has one rate of tax and no choice of regime: see old_regime" if regime == "new" else None
    if not t.earns_business_income:
        return _chosen_in_the_return(t, regime, due, warnings)
    return regime_refusal(t.regime_option, regime, due, t.filing_date, warnings)


class Form(NamedTuple):
    issues: Callable  # why this taxpayer cannot use the form
    income_and_tax: Callable  # one regime, from income to net tax
    regime_refusal: Callable = _chosen_in_the_return  # why this regime cannot be chosen


ITR1 = Form(itr1.itr1_issues, itr1.income_and_tax)
ITR2 = Form(itr2.itr2_issues, itr2.income_and_tax)
ITR3 = Form(itr3.itr3_issues, itr3.income_and_tax, _chosen_by_form)
ITR4 = Form(itr4.itr4_issues, itr4.income_and_tax, _chosen_by_form)


def form_of(t: CommonFacts) -> Form:
    if isinstance(t, Itr3Taxpayer):
        return ITR3
    if isinstance(t, Itr4Taxpayer):
        return ITR4
    return ITR2 if isinstance(t, Itr2Taxpayer) else ITR1


def _by_form(t: CommonFacts) -> bool:
    return isinstance(t, Itr3Taxpayer | Itr4Taxpayer) and t.status != "firm" and t.earns_business_income


def old_regime_chosen_by_form(t: CommonFacts, due: date) -> bool:
    """Form 10-IEA already chose the old regime for this year, whatever an earlier return of the year used."""
    if not _by_form(t):
        return isinstance(t, Itr4Taxpayer) and t.status == "firm"
    option = t.regime_option
    return option.goes_on or bool(RULES["old_regime_form"] and option.filed_on and option.filed_on <= due)


def regime_without_a_return(t: CommonFacts) -> str:
    """The regime of someone who filed no return by the due date."""
    if isinstance(t, Itr4Taxpayer) and t.status == "firm":
        return "old"
    return "old" if _by_form(t) and t.regime_option.goes_on else "new"
