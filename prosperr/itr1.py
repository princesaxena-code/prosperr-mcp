"""ITR-1: who can use it, and one regime from income to net tax."""
from .act_differences import warn_rebate
from .common import RULES, pct, round10
from .deductions import chapter_via_deductions
from .income import house_property_income, other_sources_income, salary_income
from .instalments import tax_at_years_rates
from .interest import TaxPosition
from .models import Taxpayer
from .tax import age_during_year, rebate_by_the_act, slab_tax, slabs_for, tax_on_income


def itr1_issues(t: Taxpayer) -> list[str]:
    checks = [
        (not t.resident_ordinarily, "Not resident and ordinarily resident: use ITR-2"),
        (t.ltcg_112a > RULES["ltcg_112a_limit"], "LTCG u/s 112A above Rs 1.25 lakh: use ITR-2"),
        (t.has_other_capital_gains_or_losses, "Capital gains or losses other than LTCG u/s 112A: use ITR-2"),
        (t.has_business_income, "Business or professional income: use ITR-3 or ITR-4"),
        (t.has_foreign_assets_or_income, "Foreign assets or income: use ITR-2"),
        (t.is_company_director, "Company director: use ITR-2"),
        (t.held_unlisted_shares, "Held unlisted equity shares: use ITR-2"),
        (t.has_brought_forward_loss, "Brought-forward loss: use ITR-2"),
        (t.has_section_5a_or_89a_income, "Income under s.5A or a foreign retirement account (s.89A): use ITR-2"),
        (t.has_lottery_or_other_special_rate_income, "Special-rate income such as lottery: use ITR-2"),
        (t.has_tds_194n_or_deferred_esop_tax, "TDS u/s 194N or deferred ESOP tax: use ITR-2"),
        (len(t.house_properties) > 2, "More than two house properties: use ITR-2"),
        (t.agricultural_income > RULES["agricultural_income_limit"], "Agricultural income above Rs 5,000: use ITR-2"),
    ]
    return [message for failed, message in checks if failed]


def income_and_tax(t: Taxpayer, regime: str) -> tuple[dict, TaxPosition | None]:
    """Everything up to net tax: the lines to report, and the figures interest and fees need.
    The second part is None when income is too high for ITR-1."""
    age, issues, warnings = age_during_year(t.date_of_birth), [], []

    salary = salary_income(t, regime, warnings)
    o = t.other_sources
    sources = other_sources_income(t, regime)
    other = sources["income_from_other_sources"]

    house = house_property_income(t, regime)
    if house < 0:
        if regime == "new":
            warnings.append(f"House property loss of Rs {-house} cannot be set off in the new regime and is ignored")
            house = 0
        else:
            setoff = min(-house, RULES["house_property"]["loss_setoff_cap"], salary["income_from_salary"] + other)
            if setoff < -house:
                issues.append(f"House property loss of Rs {-house - setoff} must be carried forward: use ITR-2")
            house = -setoff

    ltcg = t.ltcg_112a
    normal_gti = salary["income_from_salary"] + house + other
    deductions = chapter_via_deductions(t, regime, age, normal_gti, warnings)
    # s.288A rounds the whole total income. The slab-rate part is rounded on its own, as the official utility does.
    taxable = round10(normal_gti - deductions["total_allowed"])
    total_income = round10(normal_gti + ltcg - deductions["total_allowed"])
    # Rule 12(1)(a), proviso (IV): total income, which includes LTCG u/s 112A even if tax free. The portal's own check (117) leaves it out.
    too_high = total_income > RULES["itr1_income_limit"]
    if too_high:
        with_gain = ", counting LTCG u/s 112A" if taxable <= RULES["itr1_income_limit"] else ""
        issues.append(f"Total income is above Rs 50 lakh{with_gain}: use ITR-2 (surcharge is not computed here)")

    result = {
        "regime": regime, "usable": not issues, "issues": issues, "warnings": warnings,
        "salary": salary, "income_from_house_property": house,
        "other_sources": sources,
        "ltcg_112a_tax_free": ltcg, "gross_total_income": normal_gti + ltcg,
        "deductions_chapter_via": deductions, "total_income": total_income,
        "income_taxed_at_slab_rates": taxable,
    }
    if too_high:
        return result, None

    slab, rebate, cess = tax_on_income(taxable, total_income, regime, age)
    after_rebate = slab - rebate
    if regime == "new":
        by_the_act = slab - rebate_by_the_act(slab, 0, total_income)
        warn_rebate(after_rebate + cess, by_the_act + pct(by_the_act, RULES["cess_percent"]), warnings)
    relief = min(t.relief_section_89, after_rebate + cess)
    if relief and not (salary["gross_salary"] or o.family_pension):
        warnings.append("Section 89 relief not allowed: there is no salary or family pension")
        relief = 0
    tax = after_rebate + cess - relief

    def tax_by_instalment(i: int) -> int:
        later = sum((o.dividend_by_period or [])[i + 1:])
        s, rb, c = tax_on_income(max(0, taxable - later), max(0, total_income - later), regime, age)
        return max(0, s - rb + c - relief)

    def tax_on_portal(i: int) -> int:
        later = sum((o.dividend_by_period or [])[i + 1:])
        before_rebate = slab_tax(max(0, taxable - later), slabs_for(regime, age))
        return max(0, tax_at_years_rates(before_rebate, result) - relief)

    result.update({"tax_at_slab_rates": slab, "rebate_87A": rebate, "tax_after_rebate": after_rebate, "cess": cess,
                   "relief_89": relief, "net_tax": tax})
    return result, TaxPosition(tax=tax, tax_by_instalment=tax_by_instalment, age=age, total_income=total_income,
                               gti=normal_gti + ltcg, exemption=slabs_for(regime, age)[0][0], tax_by_instalment_on_portal=tax_on_portal)
