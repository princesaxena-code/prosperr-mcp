"""The lines of a computation, under the same names for every form."""

LINES = [  # name, label, section of the page
    ("gross_salary", "Gross salary", "Income"), ("income_from_salary", "Income from salary", "Income"),
    ("income_from_house_property", "Income from house property", "Income"), ("income_from_business", "Income from business or profession", "Income"), ("income_from_other_sources", "Income from other sources", "Income"),
    ("short_term_gains", "Short-term capital gains", "Income"), ("long_term_gains", "Long-term capital gains", "Income"),
    ("crypto_gains", "Crypto gains", "Income"), ("losses_set_off", "Losses set off", "Income"),
    ("gross_total_income", "Gross total income", "Income"), ("total_deductions", "Deductions (Chapter VI-A)", "Income"), ("total_income", "Total income", "Income"),
    ("tax_at_slab_rates", "Tax at slab rates", "Tax"), ("tax_at_special_rates", "Tax at special rates", "Tax"), ("rebate_87A", "Rebate u/s 87A", "Tax"),
    ("surcharge", "Surcharge", "Tax"), ("cess", "Health and education cess", "Tax"), ("relief_89", "Relief u/s 89", "Tax"),
    ("foreign_tax_relief", "Relief for foreign tax", "Tax"), ("relief_share_of_association", "Relief for a share of an association", "Tax"), ("net_tax", "Net tax", "Tax"),
    ("interest_234A", "Interest u/s 234A", "Interest and fee"), ("interest_234B", "Interest u/s 234B", "Interest and fee"),
    ("interest_234C", "Interest u/s 234C", "Interest and fee"), ("fee_234F", "Late filing fee u/s 234F", "Interest and fee"),
    ("total_liability", "Tax, interest and fee", "Payment"), ("tds_tcs", "TDS and TCS", "Payment"), ("advance_tax", "Advance tax", "Payment"),
    ("self_assessment_tax", "Self-assessment tax", "Payment"), ("tax_payable", "Tax to pay", "Payment"), ("refund", "Refund", "Payment"),
]
LABELS = {name: label for name, label, _ in LINES}


def _gains(r: dict, prefix: str) -> int:
    pools = (r.get("capital_gains") or {}).get("by_rate", {})
    return sum(v for k, v in pools.items() if k.startswith(prefix) and v > 0)


def lines(r: dict) -> dict[str, int]:
    """One regime of the engine's result. Lines that do not exist for the form or could not be computed are left out."""
    out = {
        "gross_salary": r["salary"]["gross_salary"], "income_from_salary": r["salary"]["income_from_salary"],
        "income_from_house_property": r["income_from_house_property"], "income_from_other_sources": r["other_sources"]["income_from_other_sources"],
        "total_deductions": r["deductions_chapter_via"]["total_allowed"],
        **{k: r[k] for k in ("gross_total_income", "total_income", "tax_at_slab_rates", "rebate_87A", "surcharge", "cess", "relief_89", "net_tax", "interest_234A",
                             "interest_234B", "interest_234C", "fee_234F", "total_liability", "tds_tcs", "advance_tax", "self_assessment_tax", "tax_payable",
                             "refund") if k in r}}
    if "business" in r:
        out["income_from_business"] = r["business"].get("income_from_business", r["business"].get("income_or_loss"))
    if "capital_gains" in r:
        out |= {"short_term_gains": _gains(r, "short_term"), "long_term_gains": _gains(r, "long_term"), "losses_set_off": sum(r["losses_set_off"].values()),
                "crypto_gains": r["tax_at_special_rates"].get("crypto", {}).get("income", 0),
                "tax_at_slab_rates": r["tax_at_slab_rates"] - r["relief_on_agricultural_income"],
                "tax_at_special_rates": sum(x["tax"] for x in r["tax_at_special_rates"].values()), "foreign_tax_relief": r["relief_90"] + r["relief_91"]}
        out |= {k: r[k] for k in ("relief_share_of_association",) if k in r}
    elif "ltcg_112a_tax_free" in r:
        out["long_term_gains"] = r["ltcg_112a_tax_free"]
    return {name: out[name] for name, *_ in LINES if name in out}
