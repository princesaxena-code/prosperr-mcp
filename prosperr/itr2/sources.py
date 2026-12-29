"""Income from other sources: what is taxed at slab rates, and what is taxed at a flat rate."""
from typing import NamedTuple

from ..common import RULES, pct
from ..income import other_sources_income
from ..models import CommonFacts
from .periods import NONE, Periods, add, in_period
from .source_models import Gift, Itr2OtherSources
from .treaties import ordinary_rate


class Sources(NamedTuple):
    net: int  # at slab rates; negative for a loss
    dividend: int  # part of it that is dividend, after interest
    dividend_periods: Periods
    race_horses: int  # negative for a loss
    lines: dict


def taxable_gifts(gifts: list[Gift]) -> int:
    """s.56(2)(x): each kind is taxed in full once it is above Rs 50,000."""
    r = RULES["gifts"]
    limit, total = r["limit"], 0
    for bucket in ([g.value for g in gifts if g.kind == "money"],
                   [g.value for g in gifts if g.kind == "other_property" and not g.paid],
                   [max(0, g.value - g.paid) for g in gifts if g.kind == "other_property" and g.paid]):
        total += sum(bucket) if sum(bucket) > limit else 0
    for g in gifts:  # each land or building is looked at on its own
        if g.kind == "land_or_building":
            shortfall = g.value - g.paid
            total += shortfall if shortfall > max(limit, pct(g.paid, r["land_tolerance_percent"])) else 0
    return total


def award_is_exempt(o: Itr2OtherSources) -> bool:
    """From April 2026: any income from an award under the land acquisition Act of 2013 (Schedule III, no. 38C)."""
    return RULES["award_for_land_is_exempt"] and o.compensation_under_2013_act


def other_sources(t: CommonFacts, o: Itr2OtherSources, regime: str, buyback: Periods, resident: bool, warnings: list) -> Sources:
    """A non-resident's dividend is left out here: it is taxed at a flat rate (s.115A)."""
    basic = other_sources_income(t.model_copy(update={"other_sources": o}), regime)
    dividend = o.dividend if resident else 0
    interest = min(o.interest_paid_to_earn_dividend, pct(dividend, RULES["dividend_interest_percent"]))  # s.57 proviso
    if interest < o.interest_paid_to_earn_dividend:
        percent = RULES["dividend_interest_percent"]
        warnings.append(f"Interest on the loan for shares was limited to {percent}% of the dividend: Rs {interest}" if percent else
                        "Interest on the loan for shares was not deducted: nothing can be deducted from dividends (s.93(2) of the new Act)")
    more = {
        "machinery_rent": o.machinery_rent - o.machinery_rent_expenses,
        "compensation_interest": 0 if award_is_exempt(o) else o.compensation_interest - o.compensation_interest // 2,  # s.57(iv)
        "gifts": taxable_gifts(o.gifts),
        "insurance_payouts": sum(max(0, p.received - p.premiums_paid) for p in o.insurance_payouts),  # s.56(2)(xiii), Rule 11UACA
        "trust_repayments": sum(max(0, p.repaid_so_far - p.issue_price - p.taxed_earlier) for p in o.trust_repayments),  # s.56(2)(xii)
        "treaty_income_at_slab_rates": sum(x.amount for x in o.treaty_income if ordinary_rate(x, resident, warnings) is None),
        "buyback_dividend": sum(buyback) if resident else 0,
    }
    net = (basic["income_from_other_sources"] - (0 if resident else o.dividend) + sum(more.values())
           - interest - o.other_expenses)
    received = tuple(o.dividend_by_period) if o.dividend_by_period else in_period(o.dividend, None)
    lines = {**basic, **{k: v for k, v in more.items() if v}, "interest_on_loan_for_dividend": interest,
             "other_expenses": o.other_expenses, "income_from_other_sources": net}
    return Sources(net, dividend - interest + more["buyback_dividend"], add(received, buyback) if resident else NONE,
                   o.race_horse_receipts - o.race_horse_expenses, lines)
