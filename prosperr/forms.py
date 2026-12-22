"""The return forms the engine knows. Everything after net tax (interest, revised returns, ITR-U) is shared by them."""
from collections.abc import Callable
from typing import NamedTuple

from . import itr1
from .itr2 import compute as itr2
from .itr2.models import Itr2Taxpayer
from .models import CommonFacts


class Form(NamedTuple):
    issues: Callable  # why this taxpayer cannot use the form
    income_and_tax: Callable  # one regime, from income to net tax


ITR1 = Form(itr1.itr1_issues, itr1.income_and_tax)
ITR2 = Form(itr2.itr2_issues, itr2.income_and_tax)


def form_of(t: CommonFacts) -> Form:
    return ITR2 if isinstance(t, Itr2Taxpayer) else ITR1
