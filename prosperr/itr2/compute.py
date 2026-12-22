"""ITR-2: who can use it here, and one regime from income to net tax."""
from ..common import RULES, round10
from ..deductions import chapter_via_deductions
from ..income import house_property_income, other_sources_income, salary_income
from ..interest import TaxPosition
from ..tax import age_during_year, slabs_for
from .losses import house_loss
from .models import NOT_BUILT, Itr2Taxpayer
from .tax import Income, tax_lines


def itr2_issues(t: Itr2Taxpayer) -> list[str]:
    self_occupied = sum(h.kind == "self_occupied" for h in t.house_properties)
    checks = [
        (t.has_business_income, "Business or professional income: use ITR-3 or ITR-4"),
        (self_occupied > RULES["max_self_occupied_houses"],
         "Only two houses can be self-occupied (s.23(4)): enter the others as let_out, with the rent they could fetch as annual_rent"),
    ]
    return ([message for failed, message in checks if failed]
            + [f"Not supported yet: {NOT_BUILT[item]}" for item in dict.fromkeys(t.items_not_covered)])


def income_and_tax(t: Itr2Taxpayer, regime: str) -> tuple[dict, TaxPosition]:
    """Everything up to net tax: the lines to report, and the figures interest and fees need."""
    age, warnings, o = age_during_year(t.date_of_birth), [], t.other_sources
    salary, sources = salary_income(t, regime, warnings), other_sources_income(t, regime)
    house = house_property_income(t, regime)
    other_heads = salary["income_from_salary"] + sources["income_from_other_sources"]
    set_off, carried_forward = house_loss(house, other_heads, regime, warnings)

    gti = other_heads + max(0, house) - set_off
    deductions = chapter_via_deductions(t, regime, age, gti, warnings)
    income = Income(round10(gti - deductions["total_allowed"]), o.dividend, t.agricultural_income)
    lines = tax_lines(income, regime, age)
    relief = min(t.relief_section_89, lines["tax_with_cess"])
    if relief and not (salary["gross_salary"] or o.family_pension):
        warnings.append("Section 89 relief not allowed: there is no salary or family pension")
        relief = 0

    def tax_by_instalment(i: int) -> int:
        later = sum((o.dividend_by_period or [])[i + 1:])
        earlier = income._replace(total=max(0, income.total - later), dividend=o.dividend - later)
        return max(0, tax_lines(earlier, regime, age)["tax_with_cess"] - relief)

    result = {
        "regime": regime, "usable": True, "issues": [], "warnings": warnings,
        "salary": salary, "income_from_house_property": house, "house_property_loss_set_off": set_off,
        "other_sources": sources, "gross_total_income": gti, "deductions_chapter_via": deductions,
        "total_income": income.total, "agricultural_income_for_rate": t.agricultural_income,
        "losses_carried_forward": {"house_property": carried_forward},
        **lines, "relief_89": relief, "net_tax": lines["tax_with_cess"] - relief,
    }
    return result, TaxPosition(tax=result["net_tax"], tax_by_instalment=tax_by_instalment, age=age, total_income=income.total,
                               gti=gti, exemption=slabs_for(regime, age)[0][0])
