"""Warnings where the Act, read word by word, gives another figure than the department's utility or portal.

The portal works these figures out itself, so the result keeps its figure and the user is told what the Act could give.
rule_checker/FINDINGS.md has the passages."""
from .common import RULES, to_date
from .models import CommonFacts


def warn_rebate(ours: int, by_the_act: int, warnings: list) -> None:
    """Both figures are tax with surcharge and cess. s.87A counts total income for the Rs 12 lakh limit; the utilities leave out income at special rates."""
    if by_the_act > ours:
        warnings.append(f"Rebate u/s 87A, new regime: tax with cess is Rs {ours} as the department's utility works it out, which looks only at income taxed at slab rates for the "
                        f"Rs 12 lakh limit. By the words of the Act, which count total income, it could be Rs {by_the_act}. The department could ask for "
                        f"the difference of Rs {by_the_act - ours} later: check with a tax professional")


def warn_minimum_tax_credit(used: int, by_the_act: int, warnings: list) -> None:
    """s.115JD(5), 115JEE(3) and 115JF(b)."""
    if by_the_act < used:
        warnings.append(f"Minimum tax credit, old regime: Rs {used} is used, as in the department's utility. The Act allows it only up to normal tax less minimum tax (s.115JD(5)), "
                        f"even if no royalty deduction is claimed this year: that is Rs {by_the_act}. The department could ask for the difference "
                        f"of Rs {used - by_the_act} later: check with a tax professional before using more")


def warn_family_pension(regime: str, deducted: int, warnings: list) -> None:
    limit = RULES["old"]["family_pension_cap"]
    if regime == "new" and deducted > limit:
        warnings.append(f"Family pension, new regime: Rs {deducted} is deducted, as the portal allows up to Rs {RULES['new']['family_pension_cap']}. By the words of s.57(iia) the limit is "
                        f"Rs {limit} this year, probably a drafting slip in the Act")


def warn_interest(t: CommonFacts, ours: dict, by_the_act: dict, warnings: list) -> None:
    """Interest lines as on the portal, and by the words of s.234A(1) and 234C(1)."""
    lines = [k for k in ours if k.startswith("interest_")]
    we, act = sum(ours[k] for k in lines), sum(by_the_act[k] for k in lines)
    if act - we <= 10:  # rounding
        return
    september = next(q for q in RULES["advance_tax"]["instalments"] if "portal_counts_until" in q)
    first, last = to_date(september["pay_by"]), to_date(september["portal_counts_until"])
    reasons = []
    if by_the_act["interest_234C"] > ours["interest_234C"]:
        paid_late = any(first < p.paid_on <= last for p in t.advance_tax)
        reasons += ["the September instalment is due by 15 Sep 2025, not 20 Sep 2025"] * paid_late
        reasons += ["a gain, dividend or winnings late in the year counts from June unless all the tax on it was paid by 31 Mar 2026 (s.234C)"] * _has_dated_income(t)
    if by_the_act.get("interest_234A", 0) > ours.get("interest_234A", 0) and any(p.paid_on > to_date(RULES["due_date"]) for p in t.self_assessment_tax):
        reasons.append("tax paid after 31 Jul 2026 does not reduce the interest for filing late (s.234A)")
    why = f", because {'; and '.join(reasons)}" if reasons else ""
    warnings.append(f"Interest: Rs {we} is as the department's utility works it out. By the words of the Act it could be Rs {act}{why}. The department could "
                    f"ask for the difference of Rs {act - we} later: check with a tax professional")


def _has_dated_income(t: CommonFacts) -> bool:
    return bool(t.other_sources.dividend_by_period or getattr(t, "sales", None) or getattr(t.other_sources, "flat_rate_income", None))
