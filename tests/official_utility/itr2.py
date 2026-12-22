"""Types an ITR-2 taxpayer into the ITR-2 utility, and pairs its results with the engine's lines.

Income under each head is typed in as the engine worked it out: those schedules are shared with ITR-1 and matched there. The
utility then does the set-off, total income, tax, rebate, surcharge and marginal relief in its own cells. What its locked macros
only copy from one cell to another is copied here the same way.
"""
from decimal import Decimal as D
from functools import reduce
from operator import getitem

from prosperr.common import RULES
from prosperr.itr2.tax import Person
from prosperr.tax import age_during_year, slab_tax

from .formulas import Sheet, Workbook
from .functions import number, rounded
from .itr2_special import cells as special_cells

TAX, LOSS = "Tax Calculated", "CYLA - BFLA"
RESIDENCE = {"resident": "RES - Resident", "not_ordinarily_resident": "NOR - Resident but Not Ordinarily Resident",
             "non_resident": "NRI - Non Resident"}
RESULTS = {  # our line, with a dot for a line inside a group: the utility's cell
    "gross_total_income": "Sheet8b.GrossTotalIncome", "total_income": "Sheet8b.TotalIncome",
    "house_property_loss_set_off": "sheet16.TotHPlossCurYrSetoff",
    "losses_carried_forward.house_property": "sheet16.BalHPlossCurYrAftSetoff",
    "tax_at_slab_rates": "Sheet9.TaxAtNormalRatesOnAggrInc",
    "relief_on_agricultural_income": "sheet9.RebateOnAgriInc", "rebate_87A": "sheet9.RebateUs88E",
    "tax_after_rebate": "Sheet9.BalTaxPayable", "surcharge": "Sheet9.SurchargeOnTaxPayable", "cess": "Sheet9.EducationCess",
    "tax_with_cess": "Sheet9.GrossTaxLiability", "minimum_tax.tax": "sheet9.TotalTax_DI", "minimum_tax_credit_earned": "AMTC.AmtCreditFwd0",
    "startup_share_tax_put_off": "sheet9.GrossTaxPayable_3b", "net_tax": "Sheet9.NetTaxLiability"}


def _slab_functions(regime: str, person: Person) -> dict:
    """Slab functions of the locked macros, written from their names and the slabs in the Act."""
    table = person.slabs(regime)
    slabs = [(D(0) if i == 0 else D(table[i - 1][0]), upper, D(rate)) for i, (upper, rate) in enumerate(table)]

    def within(income, lower, upper):
        return max(D(0), (income if upper is None else min(income, D(upper))) - lower)

    def tax(income):
        return rounded(sum(within(number(income), a, b) * rate / 100 for a, b, rate in slabs), D(0))

    def income_at(income, code):
        rate = {1: 5, 2: 20, 3: 30}.get(int(number(code)), int(number(code)))
        return sum((within(number(income), a, b) for a, b, r in slabs if r == rate), D(0))
    return {"CALCTAXPAYABLEONTINTR": tax, "CALCULATETAXPAYABLE": tax, "GETSLABBEDINCOME": income_at}


FLAT_DIVIDENDS = (38, 39, 51, 104, 111)  # rows of Schedule SI: s.115A, 115ACA, 194LBA and 115AC


def _rebate_at(limit: int, t, r: dict) -> D:
    """New regime's rebate u/s 87A if total income were only `limit`, with the highest-taxed income left out."""
    if not t.is_resident or t.status == "huf":
        return D(0)
    slab, lower, parts = r["total_income"] - sum(x["income"] for x in r["tax_at_special_rates"].values()), 0, []
    for upper, rate in RULES["new"]["slabs"]:
        parts.append((rate, max(0, min(slab, upper or slab) - lower), True))
        lower = upper
    for name, x in r["tax_at_special_rates"].items():
        rule = RULES["special_rates"].get(name, {"percent": 0})
        parts.append((rule["percent"], max(0, x["taxable"] - rule.get("free", 0)), False))
    out = r["total_income"] - limit
    for _, amount, at_slab_rates in sorted(parts, key=lambda p: -p[0]):
        slab -= min(out, amount) if at_slab_rates else 0
        out -= min(out, amount)
    tax = D(slab_tax(slab, RULES["new"]["slabs"]))
    return min(tax, D(60000)) if slab <= 1200000 else max(D(0), tax - (slab - 1200000))


def _corrected(old: bool, agricultural: int, rebate_at) -> dict:
    """Cells of the utility (V1.5) that do not follow FA 2026 s.2(2), corrected. Everything else is left as published."""
    cells = {"ExemptionUnder_TI": lambda s: s["exemption"]}  # has Rs 4 lakh for age 60 to 79 in the old regime; the Act says 3
    # when rounding takes total income a few rupees below the income at special rates, those rupees count as unused exemption
    cells["SPI - SI!U22"] = lambda s: max(D(0), number(s["Sheet8b.TotalIncome"]) - number(s["Sheet8b.IncChargeableTaxSplRates"]))
    cells["SPI - SI!F104"] = 10  # rate of a business trust's dividend to a non-resident (s.194LBA): the cell is empty
    # minimum tax on Rs 50 lakh, 1, 2 and 5 crore, for marginal relief: worked out on the whole income instead
    cells |= {f"AMT.BTax_{name}": limit * D("0.185") for name, limit in (("50L", 5000000), ("1cr", 10 ** 7), ("2cr", 2 * 10 ** 7), ("5cr", 5 * 10 ** 7))}
    if not old:  # tax on Rs 50 lakh, 1, 2 and 5 crore with agricultural income: worked out at old-regime rates
        cells |= {f"{TAX}!{c}30": lambda s, c=c: s[f"{TAX}!{c}29"] for c in ("M", "R", "W", "AB")}

        # s.2(4) table row 10: the 15% limit is for "any" dividend, so also for those taxed at a flat rate
        def with_flat_dividends(parts, column):
            return lambda s: sum(number(s[f"{TAX}!{part}"]) for part in parts) + sum(number(s[f"SPI - SI!{column}{row}"]) for row in FLAT_DIVIDENDS)
        cells |= {f"{TAX}!V309": with_flat_dividends([f"V{i}" for i in range(300, 309)], "I"),
                  f"{TAX}!U309": with_flat_dividends(["U301", "U302", "U303", "U304", "U305", "U306", "U307", "U308", "V298"], "G")}
        # tax on Rs 50 lakh, 1, 2 and 5 crore with income at special rates: worked out without the rebate u/s 87A
        for cell, parts, limit in (("B307", ("O303", "B303"), 5000000), ("B258", ("O254", "B254"), 10 ** 7), ("B331", ("S327", "B327"), 2 * 10 ** 7)):
            cells[f"{TAX}!{cell}"] = lambda s, parts=parts, limit=limit: sum(number(s[f"{TAX}!{p}"]) for p in parts) - rebate_at(limit)
        for cell, parts, tax, rate, limit in (("E262", ("E261", "B260", "G257"), "M254", D("0.10"), 10 ** 7),
                                              ("E335", ("E334", "B333", "G330"), "Q327", D("0.15"), 2 * 10 ** 7)):
            cells[f"{TAX}!{cell}"] = lambda s, parts=parts, tax=tax, rate=rate, limit=limit: max(D(0), sum(
                number(s[f"{TAX}!{p}"]) for p in parts) + rate * (number(s[f"{TAX}!{tax}"]) - rebate_at(limit)))
        # the dividend's share of slab tax, for the 15% limit: taken before the rebate
        cells[f"{TAX}!V300"] = lambda s: max(D(0), number(s["TaxAtNormalRate"]) - number(s["Sheet9.RebateUs88E"])) * number(s[f"{TAX}!V299"])

    def on_five_crore(s):  # surcharge on Rs 5 crore: the 25% on s.115BBE income is counted twice
        tax, capped, case = (number(s[f"{TAX}!{c}"]) for c in ("E355" if agricultural > 5000 else "W348", "AD332", "AE322"))
        tax -= 0 if agricultural > 5000 else number(s["Sheet9.RebateUs88E"])
        normal = tax * 15 / 100 if case == 3 else ((tax - capped) * 25 + capped * 15) / 100 if case in (4, 5) else 0
        return max(D(0), sum(number(s[f"{TAX}!{c}"]) for c in ("E355", "B354", "G351")) + normal)
    # new regime: s.2(5) table row 6 has no marginal relief above Rs 2 crore, so nothing to limit the tax to
    cells[f"{TAX}!E356"] = on_five_crore if old else D(10) ** 15
    if agricultural > 5000:  # surcharge on the same amounts: worked out on tax without the agricultural income
        cells |= {f"{TAX}!{plain}": lambda s, full=full: s[f"{TAX}!{full}"]
                  for plain, full in (("M254", "E261"), ("Q327", "E334"))}
    return cells


def filled_in(book: Workbook, t, r: dict, as_published: bool = False) -> Sheet:
    old, age = r["regime"] == "old", age_during_year(t.date_of_birth)
    other, salary = r["other_sources"]["income_from_other_sources"], r["salary"]["income_from_salary"] + r["salary_of_spouse_taxed_here"]
    dividend, royalty = r["dividend_with_limited_surcharge"], r["minimum_tax"]["deductions_added_back"]

    def taxed_at_slab_rates(s):
        return number(s["Sheet8b.TotalIncome"]) - number(s["Sheet8b.IncChargeableTaxSplRates"])
    cells = {
        "BacValue": 2 if old else 1, "age": age, "sheet1.Status": "Individual" if t.status == "individual" else "HUF",
        "sheet1.ResidentialStatus1": RESIDENCE[t.residence],
        "sheet1.PAN": "AAAPA0000A", "Sheet8b.Salaries": salary, "SAL.IncomeFromSalary1": salary, "HP.TotalIncomeChargeableUnHP": r["income_from_house_property"],
        "os.BalanceNoRaceHorse": other, "Sheet20.NetAgriculturalIncome": t.agricultural_income,
        "scvia.TotPartBchapterVIA_Calc": r["deductions_chapter_via"]["total_allowed"] - royalty, "scvia.TotPartCAandDchapterVIA_Calc": 0,
        "scvia.TotPartCchapterVIA_Calc": royalty, "scvia.Section80QQB_Calc": royalty, "scvia.Section80RRB_Calc": 0,
        "AMTC.TaxSection115JD": r["minimum_tax_credit_used"], "SAL.TotESOP": t.startup_shares.value_taxed_this_year,
        "DefAgriRebate": 0,  # refers back to itself through the relief on agricultural income, so it is taken into account here:
        "Part B - TI TTI!AC92": lambda s: min(  # the utility can put off more than the tax there is
            rounded(_startup_shares_tax(s) * 104 / 100, D(0)), number(s["Sheet9.GrossTaxLiability"])),
        "ESOP.TaxCurrAY": t.startup_shares.earlier_tax_now_due,
        "TR_TaxReliefOutsideIndiaDTAA": r["relief_90"], "TR_TaxReliefOutsideIndiaNotDTAA": r["relief_91"], "Anyother80CCH_Calc": 0, "Sheet9.Section89": r["relief_89"],
        # macro: slab tax, and the relief only when slab income is above the exemption
        "Sheet9.TaxAtNormalRatesOnAggrInc": lambda s: s["taxAggrIncm"],
        "sheet9.RebateOnAgriInc": lambda s: (s["rebateOnAgrIncm"] if number(s["Sheet8b.NetAgricultureIncomeOrOtherIncomeForRate"])
                                             and taxed_at_slab_rates(s) > number(s["exemption"]) else D(0)),
        "Sheet9.Surcharge_i": lambda s: s[f"{TAX}!G313"], "Sheet9.Surcharge_ii": lambda s: s[f"{TAX}!G314"],
        "Sheet9.EducationCess": lambda s: rounded(
            (number(s["Sheet9.BalTaxPayable"]) + number(s["Sheet9.SurchargeOnTaxPayable"])) * 4 / 100, D(0)),
        # macro: dividend for the 15% surcharge limit
        "OSSW1": taxed_at_slab_rates, "osBFLA": lambda s: s["othsrcincl.IncOfCurYrAfterSetOffBFLosses5"], "tempBBDA_New": dividend,
    }
    corrected = {} if as_published else _corrected(old, t.agricultural_income, lambda limit: _rebate_at(limit, t, r))
    return Sheet(book, special_cells(r) | cells | corrected, _slab_functions(r["regime"], Person(age, t.is_resident, t.status == "huf")))


def _startup_shares_tax(s) -> D:
    """Cells AC88 to AC90: tax on start-up shares before cess."""
    slab, tax = number(s["Part B - TI TTI!AC88"]), number(s["Sheet9.TaxAtNormalRatesOnAggrInc"])
    relief = rounded(number(s["sheet9.RebateOnAgriInc"]) * slab / tax, D(0)) if tax else D(0)
    return slab + number(s["Part B - TI TTI!AC89"]) - relief


AFTER_RELIEF = {"surcharge", "cess", "tax_with_cess", "minimum_tax_credit_earned", "startup_share_tax_put_off", "net_tax"}


def _expected(sheet: Sheet, t, r: dict) -> tuple[set, int]:
    """(lines that cannot be compared, rupees by which the rest may differ), when marginal relief applies to a person who also
    has income at special rates. The utility's tax on Rs 50 lakh, 1, 2 or 5 crore then drops the paise at each step. If there is
    agricultural income too, it leaves the special rates out and taxes the whole amount at slab rates. It also leaves out
    interest taxed at 9% and dividends of a business trust."""
    relief = number(sheet["MR_N"]) or r["marginal_relief"]
    if not relief or not r["tax_at_special_rates"]:
        return set(), 0
    return (AFTER_RELIEF, 0) if t.agricultural_income > 5000 or {"interest_194LC_9", "dividend_business_trust"} & r["tax_at_special_rates"].keys() else (set(), 4)


def differences(book: Workbook, t, r: dict, as_published: bool = False) -> dict:
    """Lines where the utility and `r`, one regime of our result for `t`, are not equal: {line: (utility, ours)}.
    `as_published` leaves the utility's own mistakes in."""
    sheet = filled_in(book, t, r, as_published)
    skipped, rupees = _expected(sheet, t, r)
    pairs = {line: (number(sheet[cell]), reduce(getitem, line.split("."), r)) for line, cell in RESULTS.items() if line not in skipped}
    return {line: (int(u), ours) for line, (u, ours) in pairs.items() if abs(u - ours) > (rupees if line in AFTER_RELIEF else 0)}
