"""Types an ITR-2 taxpayer into the ITR-2 utility, and pairs its results with the engine's lines.

Income under each head is typed in as the engine worked it out: those schedules are shared with ITR-1 and matched there. The
utility then does the set-off, total income, tax, rebate, surcharge and marginal relief in its own cells. What its locked macros
only copy from one cell to another is copied here the same way.
"""
from decimal import Decimal as D
from functools import reduce
from operator import getitem

from prosperr.tax import age_during_year, slabs_for

from .formulas import Sheet, Workbook
from .functions import number, rounded

TAX, LOSS = "Tax Calculated", "CYLA - BFLA"
RESULTS = {  # our line, with a dot for a line inside a group: the utility's cell
    "gross_total_income": "Sheet8b.GrossTotalIncome", "total_income": "Sheet8b.TotalIncome",
    "house_property_loss_set_off": "sheet16.TotHPlossCurYrSetoff",
    "losses_carried_forward.house_property": "sheet16.BalHPlossCurYrAftSetoff",
    "tax_at_slab_rates": "Sheet9.TaxAtNormalRatesOnAggrInc",
    "relief_on_agricultural_income": "sheet9.RebateOnAgriInc", "rebate_87A": "sheet9.RebateUs88E",
    "tax_after_rebate": "Sheet9.BalTaxPayable", "surcharge": "Sheet9.SurchargeOnTaxPayable", "cess": "Sheet9.EducationCess",
    "tax_with_cess": "Sheet9.GrossTaxLiability", "net_tax": "Sheet9.NetTaxLiability"}


def _slab_functions(regime: str, age: int) -> dict:
    """Slab functions of the locked macros, written from their names and the slabs in the Act."""
    slabs = [(D(0) if i == 0 else D(slabs_for(regime, age)[i - 1][0]), upper, D(rate))
             for i, (upper, rate) in enumerate(slabs_for(regime, age))]

    def within(income, lower, upper):
        return max(D(0), (income if upper is None else min(income, D(upper))) - lower)

    def tax(income):
        return rounded(sum(within(number(income), a, b) * rate / 100 for a, b, rate in slabs), D(0))

    def income_at(income, code):
        rate = {1: 5, 2: 20, 3: 30}.get(int(number(code)), int(number(code)))
        return sum((within(number(income), a, b) for a, b, r in slabs if r == rate), D(0))
    return {"CALCTAXPAYABLEONTINTR": tax, "CALCULATETAXPAYABLE": tax, "GETSLABBEDINCOME": income_at}


def _corrected(old: bool, agricultural: int) -> dict:
    """Cells of the utility (V1.5) that do not follow FA 2026 s.2(2), corrected. Everything else is left as published."""
    cells = {"ExemptionUnder_TI": lambda s: s["exemption"]}  # has Rs 4 lakh for age 60 to 79 in the old regime; the Act says 3
    if not old:  # tax on Rs 50 lakh, 1, 2 and 5 crore with agricultural income: worked out at old-regime rates
        cells |= {f"{TAX}!{c}30": lambda s, c=c: s[f"{TAX}!{c}29"] for c in ("M", "R", "W", "AB")}
    if agricultural > 5000:  # surcharge on the same amounts: worked out on tax without the agricultural income
        cells |= {f"{TAX}!{plain}": lambda s, full=full: s[f"{TAX}!{full}"]
                  for plain, full in (("M254", "E261"), ("Q327", "E334"), ("X348", "E355"))}
    return cells


def filled_in(book: Workbook, t, r: dict, as_published: bool = False) -> Sheet:
    old, age, o = r["regime"] == "old", age_during_year(t.date_of_birth), t.other_sources
    other = r["other_sources"]["income_from_other_sources"]

    def taxed_at_slab_rates(s):
        return number(s["Sheet8b.TotalIncome"]) - number(s["Sheet8b.IncChargeableTaxSplRates"])
    cells = {
        "BacValue": 2 if old else 1, "age": age, "sheet1.Status": "Individual", "sheet1.ResidentialStatus1": "RES - Resident",
        "sheet1.PAN": "AAAPA0000A", "Sheet8b.Salaries": r["salary"]["income_from_salary"],
        "SAL.IncomeFromSalary1": r["salary"]["income_from_salary"], "HP.TotalIncomeChargeableUnHP": r["income_from_house_property"],
        "os.BalanceNoRaceHorse": other, "Sheet20.NetAgriculturalIncome": t.agricultural_income,
        "scvia.TotPartBchapterVIA_Calc": r["deductions_chapter_via"]["total_allowed"], "scvia.TotPartCAandDchapterVIA_Calc": 0,
        "Anyother80CCH_Calc": 0, "Sheet9.Section89": r["relief_89"],
        # macro: house loss against salary first, then other sources
        f"{LOSS}!G8": lambda s: s[f"{LOSS}!O8"] if old else D(0),
        f"{LOSS}!G21": lambda s: min(D(other), number(s[f"{LOSS}!S8"])) if old else D(0),
        # macro: slab tax, and the relief only when slab income is above the exemption
        "Sheet9.TaxAtNormalRatesOnAggrInc": lambda s: s["taxAggrIncm"],
        "DefAgriRebate": 0,
        "sheet9.RebateOnAgriInc": lambda s: (s["rebateOnAgrIncm"] if number(s["Sheet8b.NetAgricultureIncomeOrOtherIncomeForRate"])
                                             and taxed_at_slab_rates(s) > number(s["exemption"]) else D(0)),
        "Sheet9.Surcharge_i": lambda s: s[f"{TAX}!G313"], "Sheet9.Surcharge_ii": lambda s: s[f"{TAX}!G314"],
        "Sheet9.EducationCess": lambda s: rounded(
            (number(s["Sheet9.BalTaxPayable"]) + number(s["Sheet9.SurchargeOnTaxPayable"])) * 4 / 100, D(0)),
        # macro: dividend for the 15% surcharge limit
        "OSSW1": taxed_at_slab_rates, "osBFLA": other, "tempBBDA_New": o.dividend,
    }
    corrected = {} if as_published else _corrected(old, t.agricultural_income)
    return Sheet(book, cells | corrected, _slab_functions(r["regime"], age))


def differences(book: Workbook, t, r: dict, as_published: bool = False) -> dict:
    """Lines where the utility and `r`, one regime of our result for `t`, are not equal: {line: (utility, ours)}.
    `as_published` leaves the utility's own mistakes in."""
    sheet = filled_in(book, t, r, as_published)
    pairs = {line: (number(sheet[cell]), reduce(getitem, line.split("."), r)) for line, cell in RESULTS.items()}
    return {line: (int(u), ours) for line, (u, ours) in pairs.items() if u != ours}
