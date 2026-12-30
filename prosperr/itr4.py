"""ITR-4: who can use it, and one regime from presumptive and other income to net tax. Rule 12(1)(ca)."""
from fractions import Fraction

from .basis import percent_of, rupees
from .business.presumptive import PresumptiveIncome, presumptive_income, presumptive_issues
from .common import RULES, to_date
from .interest import TaxPosition
from .itr1 import Words, small_return
from .itr2.allowed import without_barred_deductions
from .itr4_models import Itr4Taxpayer
from .models import Deductions
from .tax import age_during_year, slab_tax, slabs_for, tax_on_income

FIRMS_CAN_CLAIM = ("donations_80g_100_no_limit", "donations_80g_50_no_limit", "donations_80g_100_with_limit", "donations_80g_50_with_limit", "section_80ggc")  # VR 230
WORDS = Words("ITR-3", "Total income is above Rs 50 lakh{}: use ITR-3")
FIRM_WORDS = Words("ITR-5", "Total income is above Rs 50 lakh{}: use ITR-5")


def itr4_issues(t: Itr4Taxpayer) -> list[str]:
    p, form = t.presumptive, _larger_form(t)
    checks = [
        (not (p.businesses or p.professions or p.goods_carriages), f"No presumptive income was given: use {'ITR-5' if t.status == 'firm' else 'ITR-1 or ITR-2, or ITR-3 if there is other business income'}"),
        (t.is_llp, "A limited liability partnership cannot use presumptive income: use ITR-5"),
        (not t.resident_ordinarily, f"Not resident and ordinarily resident: use {form}"),
        (t.has_other_business, f"Business income that is not presumptive: use {form}"),
        (t.ltcg_112a > RULES["ltcg_112a_limit"], f"LTCG u/s 112A above Rs 1.25 lakh: use {form}"),
        (t.has_other_capital_gains_or_losses, f"Capital gains or losses other than LTCG u/s 112A: use {form}"),
        (t.has_foreign_assets_or_income, f"Foreign assets or income: use {form}"),
        (t.has_foreign_tax_relief, f"Relief for tax paid abroad (s.90, 91): use {form}"),
        (t.is_company_director, f"Company director: use {form}"),
        (t.held_unlisted_shares, f"Held unlisted equity shares: use {form}"),
        (t.has_brought_forward_loss, f"A loss brought forward or to be carried forward: use {form}"),
        (t.has_section_5a_or_89a_income, f"Income under s.5A or a foreign retirement account (s.89A): use {form}"),
        (t.has_lottery_or_other_special_rate_income, f"Special-rate income such as lottery or crypto: use {form}"),
        (t.has_deferred_esop_tax, f"Tax on start-up shares that was put off: use {form}"),
        (t.has_income_with_tds_in_another_name, f"Income on which tax was deducted in another person's name (Rule 12): use {form}"),
        (len(t.house_properties) > 2, f"More than two house properties: use {form}"),
        (any(h.kind == "unsold_stock" for h in t.house_properties), f"Unsold houses held for sale (s.23(5)) have no place in ITR-4: use {form}"),
        (t.status == "firm" and any(h.kind == "self_occupied" for h in t.house_properties),
         "A firm cannot live in a house (s.23(2)): enter it as let_out, with the rent it could fetch, or leave it out if the firm's business uses it (s.22)"),
        (t.agricultural_income > RULES["agricultural_income_limit"], f"Agricultural income above Rs 5,000: use {form}"),
        (t.status != "individual" and bool(t.salaries or t.other_sources.family_pension), "Only an individual can have a salary or a pension"),
    ]
    return [message for failed, message in checks if failed] + presumptive_issues(p, t.status, True, t.claims_deduction_for_units)


def _larger_form(t: Itr4Taxpayer) -> str:
    return "ITR-5" if t.status == "firm" else "ITR-3"


def _facts(t: Itr4Taxpayer, warnings: list) -> Itr4Taxpayer:
    """The taxpayer without the deductions their status, or having business income, rules out."""
    if t.status == "firm":
        kept = {name: getattr(t.deductions, name) for name in FIRMS_CAN_CLAIM}
        if t.deductions != Deductions(**kept):
            warnings.append("A firm can claim only donations u/s 80G and political contributions u/s 80GGC: the other deductions were left out")
        return t.model_copy(update={"deductions": Deductions(**kept)})
    return without_barred_deductions(t, t.status == "huf", True, warnings, business_income=True)


def _tax_of(status: str):
    """(tax at slab rates, rebate, cess) for a family or a firm. The rebate is for individuals only (s.87A)."""
    if status == "individual":
        return tax_on_income

    def tax(taxable, total_income, regime: str, age: int) -> tuple:
        due = rupees(Fraction(taxable * RULES["firm"]["percent"], 100)) if status == "firm" else slab_tax(taxable, slabs_for(regime, 0))
        return due, 0, percent_of(due, RULES["cess_percent"])
    return tax


def must_file_for_receipts(turnover: int, professional_receipts: int) -> bool:
    """s.139(1), seventh proviso, clause (iv) and Rule 12AB(i) and (ii)."""
    limits = RULES["must_file_receipts"]
    return turnover > limits["business"] or professional_receipts > limits["profession"]


def _lines(t: Itr4Taxpayer, income: PresumptiveIncome) -> dict:
    p = t.presumptive
    return {"turnover_44AD": sum(b.turnover for b in p.businesses), "income_44AD": income.business,
            "receipts_44ADA": sum(x.receipts for x in p.professions), "income_44ADA": income.profession,
            "income_44AE": income.goods_carriages, "income_from_business": income.total}


def income_and_tax(t: Itr4Taxpayer, regime: str) -> tuple[dict, TaxPosition | None]:
    notes: list = []
    facts, p, firm = _facts(t, notes), t.presumptive, t.status == "firm"
    business = presumptive_income(p, t.status, notes)
    age = age_during_year(t.date_of_birth) if t.status == "individual" else 0
    result, position = small_return(facts, regime, age, FIRM_WORDS if firm else WORDS, business.total, _tax_of(t.status), t.first_business_started_on, business.due_in_march)
    result["warnings"] = notes + result["warnings"]
    if sum(v.months_owned for v in p.goods_carriages) > 12 * RULES["presumptive"]["goods_carriages"]["most_vehicles"]:
        result["warnings"].append(f"The months of all goods carriages add up to more than 120. The Act allows it when one replaced another in the same month, but the portal refuses it in ITR-4 (VR 141): use {_larger_form(t)}")
    if firm:
        result["taxed_as_a_firm"] = True
        result["warnings"].append("A firm pays one rate of tax on its whole income. It has no choice of regime")
    result = {**result, "business": _lines(t, business), "due_date": RULES["due_date_profession"]}
    if position is None:
        return result, None
    receipts = sum(x.receipts for x in p.professions)
    return result, position._replace(
        due=to_date(RULES["due_date_profession"]), business_income=True, one_instalment=bool(business.due_in_march),
        exemption=0 if firm else position.exemption,
        must_file=firm or must_file_for_receipts(sum(b.turnover for b in p.businesses), receipts))
