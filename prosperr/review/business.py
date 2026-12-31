"""Facts and doubts about a business or profession: ITR-3 and ITR-4."""
from collections.abc import Iterator

from ..common import RULES
from .case import Ask, Case, not_given, rupees

BARS_TO_44AD = {"barred_from_44ad": "was s.44AD used in one of the five years before, and then left for a lower profit",
                "earns_commission_or_brokerage": "any commission or brokerage", "runs_an_agency": "any agency business"}
COMMON_DISALLOWANCES = {"personal": "personal or home expenses", "cash_payments": "expenses above Rs 10,000 a day paid in cash",
                        "tds_not_paid_residents": "payments on which TDS was due but not deducted or deposited", "income_tax": "income tax",
                        "penalties_and_offences": "fines and penalties", "provisions_and_reserves": "provisions and reserves"}
HIGH_PROFIT_PERCENT = 95  # our own sign that expenses may have been left out; not a limit in the law


def questions(case: Case) -> Iterator[Ask]:
    if not (case.is_itr3 or case.is_itr4):
        return
    t = case.t
    if getattr(t, "status", "") != "firm" and t.earns_business_income and not_given(t, "regime_option"):
        how = "in Form 10-IEA " if RULES["old_regime_form"] else ""
        yield Ask("regime_option", f"Was the old regime chosen {how}for an earlier year from AY 2024-25, or given up again?",
                  "With business income that choice goes on, and it can be given up only once. It decides which regimes are open", ["regime_option"])
    p = t.presumptive
    if p.businesses and (missing := not_given(p, *BARS_TO_44AD)):
        yield Ask("bars_to_44ad", "Yes or no for each: " + "; ".join(BARS_TO_44AD[m] for m in missing) + "?", "With any one of these s.44AD cannot be used",
                  [f"presumptive.{m}" for m in missing])
    if case.is_itr3:
        yield from _itr3(case)


def _itr3(case: Case) -> Iterator[Ask]:
    t = case.t
    if not_given(t, "firms"):
        yield Ask("firms", "Is the person a partner in any firm or LLP?", "Interest and pay from it are taxed, and its audit moves the due date", ["firms"])
    if missing := not_given(t, "depreciation_brought_forward"):
        yield Ask("old_depreciation", "Did last year's return carry forward any unabsorbed depreciation (Schedule UD)?", "It lowers this year's income", missing)
    if t.businesses and not_given(t.audit, "left_44ad"):
        yield Ask("left_44ad", "Was s.44AD used in any of the last five years?", "Leaving it for a lower profit can bring an audit", ["audit.left_44ad"])
    for i, b in enumerate(t.businesses, 1):
        if missing := not_given(b.not_allowed, *COMMON_DISALLOWANCES):
            yield Ask(f"not_allowed:{i}", f"Does the profit and loss account of {b.name} have any of these: " + "; ".join(COMMON_DISALLOWANCES[m] for m in missing) + "?",
                      "They are not allowed in full, and are added back to the profit", [f"businesses[{i}].not_allowed.{m}" for m in missing])
        if missing := not_given(b, "unpaid_dues", "employees_fund_shares"):
            what = {"unpaid_dues": "GST, bonus, bank interest or bills of micro and small suppliers unpaid at the end of the year",
                    "employees_fund_shares": "employees' share of PF or ESI deposited late"}
            yield Ask(f"unpaid:{i}", f"For {b.name}: any {', or any '.join(what[m] for m in missing)}?", "The law allows them only if paid in time (s.43B)", [f"businesses[{i}].{m}" for m in missing])
        if not_given(b, "asset_blocks") and b.kind != "speculation":
            yield Ask(f"assets:{i}", f"Does {b.name} use a computer, car, machinery, furniture or building of its own?",
                      "Depreciation is worked out from the value at the start of the year and what was bought and sold", [f"businesses[{i}].asset_blocks"])


def doubts(case: Case) -> Iterator[Ask]:
    if not case.is_itr3:
        return
    t = case.t
    for i, b in enumerate(t.businesses, 1):
        at = [f"businesses[{i}]"]
        if b.kind != "speculation" and b.turnover and b.net_profit * 100 > b.turnover * HIGH_PROFIT_PERCENT:
            yield Ask(f"high_profit:{i}", f"{b.name} made {rupees(b.net_profit)} on a turnover of {rupees(b.turnover)}. Were all expenses taken off?", "Hardly any expense was entered", at)
        if b.depreciation_in_books and not (b.asset_blocks or b.power_assets):
            yield Ask(f"no_assets:{i}", f"The books of {b.name} have depreciation of {rupees(b.depreciation_in_books)}, but no assets were entered. What are they?",
                      "Depreciation in the books was added back, and none under the Act was allowed", at)
        if any(a.for_specified_business for x in b.asset_blocks for a in x.bought) and b.net_profit < 0:
            yield Ask(f"specified_loss:{i}", f"Is the loss of {b.name} from a business of s.35AD?", "It can be set only against such businesses", at)
