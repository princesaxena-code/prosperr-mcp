"""Income under each head: salary (with HRA), house property and other sources."""
from .basis import on_portal
from .common import RULES, pct, to_date
from .models import CommonFacts


def hra_exemption(s) -> int:
    """s.10(13A): least of HRA received, rent less 10% of basic + DA, and 50% / 40% of basic + DA."""
    return max(0, min(s.hra_received, s.rent_paid - pct(s.basic_plus_da, 10),
                      pct(s.basic_plus_da, 50 if s.metro else 40)))


def _above_retirement_limits(t: CommonFacts, warnings: list) -> int:
    """Retirement payments entered as exempt beyond the limit in the Act. One limit covers all employers together. For a
    government gratuity or leave encashment the Act sets none; for a pensioner the employer is not known (see review/)."""
    limits, private = RULES["retirement_exempt_limits"], ("psu", "other")
    everyone = ("central_government", "state_government", "pensioner", *private)
    excess = 0
    for kind, section, categories in (("gratuity", "10(10)", private), ("leave_encashment", "10(10AA)", private),
                                      ("voluntary_retirement", "10(10C)", everyone)):
        paid = [s.retirement_pay for s in t.salaries if s.retirement_pay and s.employer_category in categories]
        total = sum(getattr(p, kind) for p in paid)
        limit = max(0, limits[kind] - max((getattr(p, f"{kind}_exempt_earlier", 0) for p in paid), default=0))
        if total > limit:
            excess += total - limit
            warnings.append(f"Exempt {kind.replace('_', ' ')} is limited to Rs {limit} (s.{section}): Rs {total - limit} is taxed")
    return excess


def salary_income(t: CommonFacts, regime: str, warnings: list) -> dict:
    old = regime == "old"
    gross = sum(s.gross_salary for s in t.salaries)
    hra = sum(hra_exemption(s) for s in t.salaries) if old else 0
    exempt = sum(s.exempt_allowances_both_regimes for s in t.salaries) - _above_retirement_limits(t, warnings)
    if old:
        exempt += sum(s.other_exempt_allowances_old_regime_only for s in t.salaries)
    net = max(0, gross - hra - exempt)
    standard = min(RULES[regime]["standard_deduction"], net)
    entertainment = professional = 0
    if old:
        entertainment = min(RULES["deductions"]["entertainment_cap"], sum(
            min(s.entertainment_allowance, s.basic_plus_da // 5) for s in t.salaries
            if s.employer_category in ("central_government", "state_government")), net - standard)
        if not RULES["deductions"]["entertainment_cap"]:
            if any(s.entertainment_allowance for s in t.salaries):
                warnings.append("Entertainment allowance not deducted: s.19 of the new Act has no such deduction")
        elif any(s.entertainment_allowance and s.employer_category == "psu" for s in t.salaries):
            warnings.append("Entertainment allowance not deducted for a PSU employee: s.16(ii) covers only salary from "
                            "the Government, though the CBDT validation rules would accept it")
        professional = min(sum(s.professional_tax for s in t.salaries), net - standard - entertainment)
    return {"gross_salary": gross, "hra_exemption": hra, "other_exempt_allowances": exempt,
            "standard_deduction": standard, "entertainment_allowance": entertainment,
            "professional_tax": professional,
            "income_from_salary": net - standard - entertainment - professional}


def stock_issue(t: CommonFacts) -> str | None:
    """s.23(5): the annual value is nil for two years only."""
    start = to_date(RULES["fy_end"]).year - 1
    for h in t.house_properties:
        if h.kind == "unsold_stock" and h.completed_on and h.completed_on.year + (h.completed_on.month > 3) + 2 <= start:
            return "The two years of s.23(5) for an unsold house are over: enter it as let_out, with the rent it could fetch as annual_rent"
    return None


def self_occupied_interest(t: CommonFacts) -> int:
    """Interest allowed u/s 24(b) on self-occupied property, old regime."""
    r = RULES["house_property"]
    own = [h for h in t.house_properties if h.kind == "self_occupied"]
    normal = sum(h.loan_interest for h in own if not h.repairs_or_pre_1999_loan)
    restricted = min(sum(h.loan_interest for h in own if h.repairs_or_pre_1999_loan),
                     r["self_occupied_interest_cap_repairs_or_old_loan"])
    return min(normal + restricted, r["self_occupied_interest_cap"])


def other_sources_income(t: CommonFacts, regime: str) -> dict:
    """Income taxed at slab rates, after the family pension deduction: a third, up to a limit (s.57(iia))."""
    o, limit = t.other_sources, RULES[regime]["family_pension_cap"]
    if on_portal():
        limit = RULES[regime].get("family_pension_cap_on_portal", limit)
    pension_deduction = min((o.family_pension + 1) // 3, limit)
    return {"family_pension_deduction": pension_deduction, "income_from_other_sources":
            o.savings_interest + o.deposit_interest + o.dividend + o.other + o.family_pension - pension_deduction}


def house_property_income(t: CommonFacts, regime: str) -> int:
    """Net income (or loss) under the head, before set-off against other heads."""
    rate, total = RULES["house_property"]["standard_deduction_percent"], 0
    for h in t.house_properties:
        total += h.arrears_of_rent_received - pct(h.arrears_of_rent_received, rate)
        if h.kind == "let_out":
            annual_value = max(0, h.annual_rent - h.unrealised_rent - h.municipal_taxes_paid)
            total += annual_value - pct(annual_value, rate) - h.loan_interest
        elif h.kind == "unsold_stock":  # s.23(5): no annual value, so the interest is a loss
            total -= h.loan_interest
    # The new regime allows no s.24(b) interest on self-occupied property.
    return total - (self_occupied_interest(t) if regime == "old" else 0)
