"""Alternate minimum tax and its credit (Chapter XII-BA), and relief for tax paid abroad (s.90, 91, Rule 128)."""
from fractions import Fraction
from typing import NamedTuple

from ..basis import on_portal, percent_of, rupees
from ..common import RULES, round10, year_number
from .models import Itr2Taxpayer
from .tax import Income


class MinimumTax(NamedTuple):
    income: int  # adjusted total income
    before_cess: int  # with surcharge; 0 if the chapter does not apply

    @property
    def tax(self) -> int:
        return self.before_cess + percent_of(self.before_cess, RULES["cess_percent"])


def minimum_tax(total_income: int, royalty_deduction: int, regime: str, whoever: bool = False, at_lower_rate: int = 0) -> MinimumTax:
    """s.115JC and 115JEE: only if a deduction that it adds back (`royalty_deduction`) was claimed and adjusted income is above Rs 20 lakh. Old regime only.
    `whoever` leaves these conditions out, for `room_for_credit`: from April 2026 the regime too (s.206(2)(i) of the new Act). As in Schedule AMT, the rate applies to the income before rounding, and the surcharge limits to the rounded income.
    `at_lower_rate` is income of a unit in an International Financial Services Centre (s.115JC(4)(i))."""
    r, income = RULES["minimum_tax"], total_income + royalty_deduction
    if regime == "new" and not (whoever and r["credit_in_new_regime"]) or not whoever and (not royalty_deduction or income <= r["income_limit"]):
        return MinimumTax(income, 0)

    def tax_on(amount: int) -> int:
        lower = Fraction(min(at_lower_rate, income) * amount, income or 1)
        return rupees(((amount - lower) * Fraction(str(r["percent"])) + lower * r["ifsc_percent"]) / 100)
    # FA 2026 s.2(4) table row 1 and s.2(5): the surcharge rates and relief of the old regime, on adjusted income.
    rates = [(0, 0), *RULES["old"]["surcharge"]]
    step = max(i for i, (floor, _) in enumerate(rates) if round10(income) > floor or not i)
    due = tax_on(income)
    if step:
        floor = rates[step][0]
        most = tax_on(floor) * Fraction(100 + rates[step - 1][1], 100) + round10(income) - floor
        due += rupees(min(Fraction(due * rates[step][1], 100), most - due))
    return MinimumTax(income, due)


def room_for_credit(tax_with_cess, total_income: int, royalty_deduction: int, regime: str, at_lower_rate: int = 0):
    """How much earlier credit can be used: normal tax less minimum tax (s.115JD(5)), even if no royalty is claimed now or income is up to
    Rs 20 lakh (s.115JEE(3)). The portal takes the minimum tax as nil then."""
    return max(0, tax_with_cess - minimum_tax(total_income, royalty_deduction, regime, whoever=not on_portal(), at_lower_rate=at_lower_rate).tax)


def use_credits(t: Itr2Taxpayer, room, warnings: list) -> tuple[int, dict[str, int]]:
    """(credit used, credit left by year), oldest first, up to `room`. Credit lasts for fifteen assessment years."""
    used, left = 0, {}
    this_year = year_number()
    for credit in sorted(t.minimum_tax_credits, key=lambda c: c.assessment_year):
        take = min(credit.amount, max(0, room - used))
        used += take
        if credit.amount > take and this_year - int(credit.assessment_year[:4]) < RULES["minimum_tax"]["credit_years"]:
            left[credit.assessment_year] = credit.amount - take
        elif credit.amount > take:
            warnings.append(f"Minimum tax credit of AY {credit.assessment_year} expires this year")
    return used, left


def foreign_tax_relief(t: Itr2Taxpayer, income: Income, lines: dict, minimum: MinimumTax, warnings: list) -> tuple[dict, int]:
    """({"relief_90": …, "relief_91": …}, minimum tax credit lost). If minimum tax is due, the relief is worked out on it (Rule
    128(6)), and what it adds to the relief on normal tax does not count as minimum tax credit (Rule 128(7))."""
    normal = _relief(t, Fraction(lines["tax_with_cess"], income.total or 1), lines)
    if not t.foreign_income or t.residence == "resident":
        if minimum.tax <= lines["tax_with_cess"]:
            return normal, 0
        on_minimum = _relief(t, Fraction(minimum.tax, minimum.income), None)
        return on_minimum, max(0, sum(on_minimum.values()) - sum(normal.values()))
    warnings.append("Relief for foreign tax not allowed: foreign income is not taxed in India for this residential status")
    return dict.fromkeys(normal, 0), 0


def _relief(t: Itr2Taxpayer, average: Fraction, lines: dict | None) -> dict[str, int]:
    """For each source, the lower of the foreign tax and the Indian tax on the same income."""
    out = {"relief_90": 0, "relief_91": 0}
    grossed_up = Fraction(lines["tax_with_cess"], lines["tax_after_rebate"] or 1) if lines else 0  # adds surcharge and cess
    for f in t.foreign_income:
        rate = average
        own = lines and lines["tax_at_special_rates"].get(f.kind)
        if own and f.treaty_country:  # Rule 128(5)(i): the tax payable on that income; s.91 always uses the average rate
            rate = Fraction(own["tax"], own["income"] or 1) * grossed_up
        out["relief_90" if f.treaty_country else "relief_91"] += min(f.tax_paid, rupees(f.income * rate))
    return out
