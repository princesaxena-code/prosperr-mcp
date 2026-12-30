"""Set-off of business losses and unabsorbed depreciation, for ITR-3: s.32(2), 71(2A), 72, 73 and 73A. losses.py calls it between its own steps."""
from collections.abc import Callable
from typing import NamedTuple

from ..business.models import OldAllowance, SpecifiedLoss
from ..business.profit import BusinessIncome

BUSINESS_POOLS = ("business", "specified", "speculation")  # speculation profit last, as an old speculation loss lasts only four years and has no other use
POOLS = ("salary", "other_heads", "short_term_slab", *BUSINESS_POOLS, "presumptive")  # taxed at slab rates; salary first, as fewest losses can use it


class BusinessLosses(NamedTuple):
    """What the set-off needs to know beyond ITR-2."""
    income: BusinessIncome
    salary: int
    specified: list[SpecifiedLoss]
    depreciation: list[OldAllowance]

    def pools(self) -> dict[str, int]:
        i = self.income
        return {"salary": self.salary, "business": i.ordinary, "speculation": i.speculation, "specified": i.specified, "presumptive": i.protected}


def _in_other_heads(pool: str) -> bool:
    return pool != "salary"  # s.71(2A)


def set_off_this_year(b: BusinessLosses, state, used: dict, carried: dict) -> None:
    """Within the head first (s.70, 73(1), 73A(1)), then against every head but salary (s.71). Depreciation goes last."""
    depreciation = state.use_in(BUSINESS_POOLS, "this_years_depreciation", b.income.depreciation_left)
    loss = max(0, -b.income.ordinary)
    rest = state.use("business_loss", state.use_in(BUSINESS_POOLS, "business_loss", loss), _in_other_heads)
    used["business_loss"], carried["business"] = loss - rest, rest
    rest = state.use("this_years_depreciation", depreciation, _in_other_heads)
    used["this_years_depreciation"], carried["depreciation"] = b.income.depreciation_left - rest, rest
    carried["speculation"], carried["specified"] = max(0, -b.income.speculation), max(0, -b.income.specified)


def _without_barred(x: OldAllowance, regime: str, what: str, warnings: list) -> int:
    barred = x.from_deductions_barred_in_new_regime if regime == "new" else 0
    if barred:
        warnings.append(f"AY {x.assessment_year}: Rs {barred} of the {what} came from deductions the new regime does not allow, and is lost in it (s.115BAC(2)(ii))")
    return x.amount - barred


def _oldest_first(items: list, kind: str, amount_of: Callable, use: Callable) -> tuple[int, dict]:
    set_off, left = 0, {}
    for x in sorted(items, key=lambda x: x.assessment_year):
        amount = amount_of(x)
        rest = use(kind, amount) if amount else 0
        set_off += amount - rest
        if rest:
            left[x.assessment_year] = rest
    return set_off, left


def set_off_specified(b: BusinessLosses, regime: str, state, used: dict, by_year: dict, warnings: list) -> None:
    """s.73A(2): against profit of specified businesses, without a time limit."""
    def amount(x: SpecifiedLoss) -> int:
        if not x.return_filed_on_time:
            warnings.append(f"AY {x.assessment_year}: loss of a specified business cannot be used, as that return was filed late (s.80)")
            return 0
        return _without_barred(x, regime, "loss of a specified business", warnings)
    used["earlier_specified_loss"], by_year["specified"] = _oldest_first(
        b.specified, "earlier_specified_loss", amount, lambda kind, loss: state.use_in(("specified",), kind, loss))


def set_off_depreciation(b: BusinessLosses, regime: str, state, used: dict, by_year: dict, warnings: list) -> None:
    """s.32(2) with 72(2): after every earlier business loss, against all heads but salary, business first. No time limit, and no need of a return on time."""
    def against(kind: str, amount: int) -> int:
        if b.income.no_earlier_losses:
            return amount
        return state.use(kind, state.use_in(BUSINESS_POOLS, kind, amount), _in_other_heads)
    used["earlier_depreciation"], by_year["depreciation"] = _oldest_first(
        b.depreciation, "earlier_depreciation", lambda x: _without_barred(x, regime, "unabsorbed depreciation", warnings), against)


def used_in_the_head(against: dict[str, dict[str, int]]) -> int:
    """Business losses and depreciation set against business income, which leaves less income for the other losses."""
    kinds = ("this_years_depreciation", "business_loss", "earlier_speculation_loss", "earlier_specified_loss", "earlier_business_loss", "earlier_depreciation")
    return sum(amount for kind in kinds for pool, amount in against.get(kind, {}).items() if pool in BUSINESS_POOLS)
