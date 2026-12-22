"""Gains, losses and flat-rate income of an ITR-2 taxpayer, typed into the utility's cells after the engine worked them out.

The utility's own macros share out losses between kinds of income, and let a person change the shares. The engine's shares are
typed in, and the utility's cells then add up the income that is left and work out the tax."""
from decimal import Decimal as D

SI, LOSS = "SPI - SI", "CYLA - BFLA"
ROW = {  # our name: the row of Schedule SI
    "provident_fund_withdrawn_early": 18, "short_term_111A": 21, "long_term_112": 23, "long_term_112A": 28, "lottery": 31,
    "online_games": 32, "short_term_115AD": 33, "dividend_115A": 38, "dividend_ifsc": 39, "interest_foreign_currency": 40,
    "interest_infrastructure_fund": 41, "interest_194LC": 42, "interest_194LD": 43, "interest_business_trust": 44,
    "units_foreign_currency": 45, "royalty_or_technical_fees": 47, "interest_115AC": 48, "long_term_115AC": 50, "gdr_dividend": 51,
    "long_term_115ACA": 53, "fpi_income": 54, "fpi_interest_194LD": 55, "sportsperson_or_entertainer": 60, "unexplained": 63,
    "patent": 65, "carbon_credits": 67, "nri_investment_income": 68, "long_term_115E": 72, "interest_194LC_4": 103,
    "dividend_business_trust": 104, "interest_194LC_9": 107, "fpi_dividend": 109, "dividend_115AC": 111, "crypto": 114}
CURRENT = {  # gains of the year by rate, after losses within the head
    "20": "IHLA.Eiii7_CurrYrCapGain20", "30": "IHLA.Eiii7_CurrYrCapGain", "slab": "IHLA.Eiv7_CurrYrCapGain",
    "short_treaty": "IHLA.Ev7_DTAArates", "12.5": "IHLA.Eviii7_CurrYrCapGain12", "long_treaty": "IHLA.E_LTCGv7_DTAArates"}
CYLA_ROW = {"20": 14, "30": 15, "slab": 16, "short_treaty": 17, "12.5": 19, "long_treaty": 21}
BFLA_ROW = {"20": 40, "30": 41, "slab": 42, "short_treaty": 43, "12.5": 45, "long_treaty": 47}


def _group(pool: str) -> str:
    if "treaty" in pool:
        return "short_treaty" if pool.startswith("short") else "long_treaty"
    return {"short_term_111A": "20", "short_term_115AD": "30", "short_term_slab": "slab"}.get(pool, "12.5")


def _by_group(amounts: dict[str, int]) -> dict[str, int]:
    out = dict.fromkeys(CURRENT, 0)
    for pool, amount in amounts.items():
        if pool != "other_heads" and not pool.endswith("buyback"):
            out[_group(pool)] += max(0, amount)
    return out


def _losses(r: dict) -> dict:
    """The set-off tables: the engine's shares, with those against salary, house and other sources split as the form asks."""
    against, cells = r["losses_set_off_against"], {}
    house, other = against.get("house_property_loss", {}), against.get("other_sources_loss", {})
    for column, losses in (("G", house), ("I", other)):
        for group, amount in _by_group(losses).items():
            cells[f"{LOSS}!{column}{CYLA_ROW[group]}"] = amount
    # The order within these heads does not change the tax, but the forms work out the dividend's limit and the tax on start-up
    # shares from what is left: the loss goes against other income first, then salary, then dividend.
    horses, sources = max(0, r["race_horses"]), max(0, r["other_sources"]["income_from_other_sources"])
    salary = r["salary"]["income_from_salary"] + r["salary_of_spouse_taxed_here"]
    dividend = min(sources, r["dividend_with_limited_surcharge"])
    # House income that an earlier house loss is set against must still be there after this year's losses.
    house_income = max(0, r["income_from_house_property"]) - sum(against.get("earlier_house_property_loss", {}).values())
    left = other.get("other_heads", 0)
    for cell, room in (("I23", horses), ("I9", max(0, house_income)), ("I8", salary)):
        cells[f"{LOSS}!{cell}"] = min(left, room)
        left -= min(left, room)
    horses -= int(cells[f"{LOSS}!I23"])
    left = house.get("other_heads", 0)
    for cell, room in (("G22", sources - dividend), ("G23", horses), ("G8", salary - int(cells[f"{LOSS}!I8"]))):
        cells[f"{LOSS}!{cell}"] = min(left, room)
        left -= min(left, room)
    cells[f"{LOSS}!G22"] += left
    earlier = {}
    for kind in ("short_term", "long_term"):
        for pool, amount in against.get(f"earlier_{kind}_loss", {}).items():
            earlier[pool] = earlier.get(pool, 0) + amount
    for group, amount in _by_group(earlier).items():
        cells[f"{LOSS}!G{BFLA_ROW[group]}"] = amount
    cells[f"{LOSS}!G35"] = sum(against.get("earlier_house_property_loss", {}).values())
    cells[f"{LOSS}!G49"] = sum(against.get("earlier_race_horses_loss", {}).values())
    return cells


def cells(r: dict) -> dict:
    gains = r["capital_gains"]
    within = {}
    for kind in ("short_term_loss", "long_term_loss"):
        for pool, amount in r["losses_set_off_against"].get(kind, {}).items():
            within[pool] = within.get(pool, 0) + amount
    this_year, used = _by_group(gains["by_rate"]), _by_group(within)
    out = {name: this_year[group] - used[group] for group, name in CURRENT.items()}
    lines = r["tax_at_special_rates"]
    out |= {f"{SI}!G{row}": lines.get(name, {}).get("income", 0) for name, row in ROW.items() if name != "crypto"}
    for row, prefix in ((73, "short_term"), (74, "long_term"), (19, None)):  # treaty rates: the tax is typed in too
        treaty = [x for name, x in lines.items() if "treaty" in name and (
            name.startswith(prefix) if prefix else not name.startswith(("short_term", "long_term")))]
        out |= {f"{SI}!G{row}": sum(x["income"] for x in treaty), f"{SI}!H{row}": sum(x["income"] for x in treaty),
                f"{SI}!I{row}": sum(x["tax"] for x in treaty)}
    other = [name for name in lines if name != "crypto" and not name.startswith(("short_term", "long_term"))]
    return out | _losses(r) | {
        f"{SI}!I18": lines.get("provident_fund_withdrawn_early", {}).get("tax", 0), "LTCG.B1g_ImmpropertyB1e1c": gains["tax_on_old_land_ignored"],
        "CG.C_TotScheduleCGForTotalVDA": lines.get("crypto", {}).get("income", 0),
        "os.IncomeChargeableSpecialRates": sum(lines[name]["income"] for name in other),
        "os.BalanceOwnRaceHorse": r["race_horses"],
        "sheet9.TaxAtSpecialRates": lambda s: s["SI.TotSplRateIncTax"]}
