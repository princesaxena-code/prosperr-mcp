"""One warning where the department's portal works out another total than the Act gives. The result keeps the Act's figures.
rule_checker/results/2025-26/FINDINGS.md has the passages."""
from .common import RULES, in_words, to_date
from .models import CommonFacts

ROUNDING = 10  # rupees


def warn_portal_total(t: CommonFacts, ours: dict, portal: dict) -> None:
    """Both are one regime of the same return: `portal` was worked out inside basis.as_on_portal()."""
    if not RULES["portal_is_known"]:  # nobody can say yet how the portal will work out this year
        return
    total = "total_payable" if "total_payable" in ours else "total_liability"
    if total not in ours or total not in portal or abs(ours[total] - portal[total]) <= ROUNDING:
        return
    act, there = ours[total], portal[total]
    advice = (f"Paying only the portal's figure could bring a demand for the difference of Rs {act - there} later" if act > there else
              f"The portal may ask for the difference of Rs {there - act}")
    ours["warnings"].append(f"Portal: tax, interest and fees are Rs {act} by the Act, and Rs {there} as the department's portal works them out. "
                            f"{'; '.join(_reasons(t, ours, portal))}. {advice}: check with a tax professional before filing")


def _reasons(t: CommonFacts, ours: dict, portal: dict) -> list[str]:
    pension, limits = "family_pension_deduction", RULES["new"]
    checks = [
        (ours["other_sources"][pension] < portal["other_sources"][pension],
         f"Family pension: the portal deducts up to Rs {limits['family_pension_cap_on_portal']}, but s.57(iia) gives only Rs {limits['family_pension_cap']} "
         "this year, probably a drafting slip in the Act"),
        (ours["regime"] == "new" and ours["rebate_87A"] != portal["rebate_87A"] and _has_gains_or_flat_rates(ours),
         "Rebate u/s 87A: the portal looks only at income taxed at slab rates for the Rs 12 lakh limit, but the Act counts total income"),
        (ours.get("minimum_tax_credit_used", 0) != portal.get("minimum_tax_credit_used", 0),
         f"Minimum tax credit: the portal uses Rs {portal.get('minimum_tax_credit_used')}, but the Act allows it only up to normal tax less minimum tax, "
         f"Rs {ours.get('minimum_tax_credit_used')} (s.115JD(5), 115JEE(3))"),
        (any(pool.startswith("lottery") for taken in ours.get("losses_set_off_against", {}).values() for pool in taken),
         "Losses: a house or other-source loss was set against winnings. s.70 and 71 allow it, but the portal has no place for it and some read s.58(4) "
         "and 115BB against it"),
        (ours["deductions_chapter_via"]["total_allowed"] > portal["deductions_chapter_via"]["total_allowed"],
         "Deductions: the portal allows those on the profit of units (s.10AA, 80-IA to 80JJAA) only up to the business profit left after losses, but the Act "
         "allows them up to the total income (Explanation to s.10AA(1); Supreme Court in Reliance Energy, 2021). It also refuses 80TTA to a non-resident, which s.80TTA does not"),
        (any(ours["deductions_chapter_via"].get(s, 0) < portal["deductions_chapter_via"].get(s, 0) for s in ("80TTA", "80TTB")),
         "Deduction for interest: losses have used up the interest income. s.80TTA and 80TTB need interest that the gross total income includes, but the portal's ITR-2 gives the deduction anyway"),
        *_interest_reasons(t, ours, portal)]
    return [text for applies, text in checks if applies]


def _has_gains_or_flat_rates(r: dict) -> bool:
    return bool(r.get("ltcg_112a_tax_free") or r.get("tax_at_special_rates"))


def _presumptive(t: CommonFacts) -> bool:
    p = getattr(t, "presumptive", None)
    return bool(p and (p.businesses or p.professions))


def _interest_reasons(t: CommonFacts, ours: dict, portal: dict) -> list[tuple[bool, str]]:
    september = next(q for q in RULES["advance_tax"]["instalments"] if "portal_counts_until" in q)
    due = to_date(ours.get("due_date", RULES["due_date"]))
    first, last = to_date(september["pay_by"]), to_date(september["portal_counts_until"])
    more_234c, less_234c = (a > b for a, b in ((ours["interest_234C"], portal["interest_234C"]), (portal["interest_234C"], ours["interest_234C"])))
    dated = t.other_sources.dividend_by_period or getattr(t, "sales", None) or getattr(t.other_sources, "flat_rate_income", None)
    return [
        (more_234c and any(first < p.paid_on <= last for p in t.advance_tax),
         "Interest u/s 234C: the September instalment was due by 15 Sep 2025, but the portal counts it until 20 Sep 2025"),
        (more_234c and bool(dated),
         "Interest u/s 234C: a gain, dividend or winnings late in the year counts from June unless all the tax on it was paid by 31 Mar 2026"),
        (less_234c and _presumptive(t), "Interest u/s 234C: with income u/s 44AD or 44ADA, all advance tax is due once, by 15 March (s.211(1)(b)), "
         "but the portal asks for the tax on the other income in four instalments"),
        (less_234c and bool(dated) and bool(ours.get("surcharge")),
         "Interest u/s 234C: on income that came before an instalment, the portal takes the surcharge rate of the whole year"),
        (ours["interest_234A"] > portal["interest_234A"] and any(p.paid_on > due for p in t.self_assessment_tax),
         f"Interest u/s 234A: tax paid after {in_words(due)} does not reduce it")]
