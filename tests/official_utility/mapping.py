"""Types one of our taxpayers into the utility's cells, and pairs its results with the engine's lines."""
from prosperr.income import self_occupied_interest
from prosperr.tax import age_during_year

from .formulas import Sheet, Workbook, number

EMPLOYER = {"central_government": "Central Government", "state_government": "State Government",
            "psu": "Public Sector Undertaking", "other": "Others", "pensioner": "Pensioners - Others"}
DISABILITY = {"none": "(Select)", "disability": "1. Disability", "severe": "2. Severe disability"}
HOUSE_CELLS = (("K21", "I22", "I23", "K8", "I28", "K38", "H16"), ("K57", "I58", "I59", "K44", "I64", "K74", "H52"))


def _salary(t, old, r) -> dict:
    s = t.salaries[0] if t.salaries else None  # the utility has one employer category and one HRA schedule
    if not s:
        return {"sheet1.EmployerCategory1": "Not Applicable (eg. Family pension etc)"}
    cells = {"sheet1.EmployerCategory1": EMPLOYER[s.employer_category], "IncD.Allowances": s.gross_salary,
             "Income Details!Z66": s.exempt_allowances_both_regimes, "IncD.Section80CCD": s.employer_nps_80ccd2}
    if old:
        cells |= {"Income Details!Z67": s.other_exempt_allowances_old_regime_only, "IncD.Deduction16ic": s.professional_tax,
                  "IncD.Deduction16": r["salary"]["entertainment_allowance"]}
        if s.hra_received:
            cells |= {"Sch10of13A_ActlHRArecivedA": s.hra_received, "Sch10of13A_ActlRentpaid": s.rent_paid,
                      "Sch10of13A_BasicSalary": s.basic_plus_da,
                      "Sch10of13A_50Por40Pofsalary": (s.basic_plus_da * (50 if s.metro else 40) + 50) // 100}
    return cells


def _houses(t, old) -> dict:
    # HP!K37 is hidden by its author, so it is worked out from its label on the form, "Total (1g+1h)".
    cells = {"HP!K37": lambda sheet: number(sheet["HP!I27"]) + number(sheet["HP!I28"])}
    room = self_occupied_interest(t) if old else 0
    for h, names in zip(t.house_properties, HOUSE_CELLS):
        own = h.kind == "self_occupied"
        interest = min(room, h.loan_interest) if own else h.loan_interest
        room -= interest if own else 0
        arrears = h.arrears_of_rent_received - (h.arrears_of_rent_received * 30 + 50) // 100
        values = (h.annual_rent, h.unrealised_rent, h.municipal_taxes_paid, 100, interest, arrears,
                  "Self Occupied" if own else "Let Out")
        cells |= {f"HP!{c}": v for c, v in zip(names, values)}
    return cells


def _other_income(t) -> dict:
    o = t.other_sources
    rows = [("Interest from Savings Bank Account", o.savings_interest), ("Family pension", o.family_pension),
            ("Interest from Deposit (Bank/Post Office/Cooperative Society)", o.deposit_interest), ("Any Other", o.other)]
    cells = {"IncD.Div": o.dividend, "IncD.LessDeduction57": lambda sheet: sheet["IncD.LessDeduction57New"],
             "IncD.Sale_LTCG": t.ltcg_112a}
    for row, (nature, amount) in enumerate(rows, 87):
        cells |= {f"Income Details!J{row}": nature, f"Income Details!AO{row}": amount}
    return cells


def _rent_claim(t, r) -> int:
    """What a person types for 80GG. Rent less 10% of income is theirs to work out; the utility applies the other limits."""
    d, allowed = t.deductions, r["deductions_chapter_via"]
    if any(s.hra_received for s in t.salaries):
        return 0
    if d.donations_80g_100_with_limit or d.donations_80g_50_with_limit:
        return allowed.get("80GG", 0)  # 80G and 80GG depend on each other, so the settled figure is typed in
    others = sum(v for k, v in allowed.items() if k not in ("80GG", "total_allowed"))
    income = max(0, r["gross_total_income"] - r["ltcg_112a_tax_free"] - others)
    return max(0, d.rent_paid_80gg - (income * 10 + 50) // 100)


def _deductions(t, old, r) -> dict:
    d, o, allowed = t.deductions, t.other_sources, r["deductions_chapter_via"]
    central = any(s.employer_category == "central_government" for s in t.salaries)
    cells = {"IncD.AnyOtherDeductions": (d.section_80cch_government + (d.section_80cch if old else 0)) * central}
    if not old:
        return cells
    senior = age_during_year(t.date_of_birth) >= 60
    return cells | {
        "IncD.Section80C": d.section_80c, "IncD.Section80CCD_SE": d.section_80ccd1, "IncD.Section80CCD1B_SE": d.section_80ccd1b,
        "Self_And_Family_80D": allowed.get("80D", 0),  # the utility's split limits are in its macros
        "IncD.Section80DDB": d.section_80ddb, "SELECT80DDS": "2" if d.section_80ddb_patient_senior else "1",
        "Naturedisability_80DD": DISABILITY[d.section_80dd], "Naturedisability_80U": DISABILITY[d.section_80u],
        "IncD.Section80E": d.section_80e, "IncD.Section80EE": d.section_80ee if "80EE" in allowed else 0,
        "IncD.Section80EEA": d.section_80eea if "80EEA" in allowed else 0, "IncD.Section80EEB": d.section_80eeb,
        "80G!M8": d.donations_80g_100_no_limit, "80G!M22": d.donations_80g_50_no_limit,
        "80G!M35": d.donations_80g_100_with_limit, "80G!M48": d.donations_80g_50_with_limit,
        "80GGA!N8": d.section_80gga, "80GGC!G8": d.section_80ggc, "IncD.Section80GG": _rent_claim(t, r),
        "IncD.Section80TTA": 0 if senior else o.savings_interest,
        "IncD.Section80TTB": o.savings_interest + o.deposit_interest if senior else 0}


def _from_macros(r) -> dict:
    """Cells the utility fills by macro, and taxes already paid."""
    return {"IncD.TotalTaxPayable": r["tax_at_slab_rates"], "IncD.Section89": r["relief_89"],
            "IncD.IntrstPayUs234A": r["interest_234A"], "IncD.IntrstPayUs234B": r["interest_234B"],
            "IncD.IntrstPayUs234C": r["interest_234C"], "IncD.IntrstPayUs234F": r["fee_234F"],
            "IncD.AdvanceTax": r["advance_tax"], "IncD.TDS": r["tds_tcs"], "IncD.SelfAssessmentTax": r["self_assessment_tax"]}


DEDUCTION_CELLS = {
    "80C/80CCC/80CCD(1)": ("IncD.Section80C_Calc", "IncD.Section80CCD_Calc_SE"), "80CCD(1B)": ("IncD.Section80CCD1B_Calc_SE",),
    "80CCD(2)": ("IncD.Section80CCD_Calc",), "80DD": ("IncD.Section80DD_Calc",), "80DDB": ("IncD.Section80DDB_Calc",),
    "80E": ("IncD.Section80E_Calc",), "80EE": ("IncD.Section80EE_Calc",), "80EEA": ("IncD.Section80EEA_Calc",),
    "80EEB": ("IncD.Section80EEB_Calc",), "80G": ("IncD.Section80G_Calc",), "80GG": ("IncD.Section80GG_Calc",),
    "80GGA": ("IncD.Section80GGA_Calc",), "80GGC": ("IncD.Section80GGC_Calc",), "80TTA": ("IncD.Section80TTA_Calc",),
    "80TTB": ("IncD.Section80TTB_Calc",), "80U": ("IncD.Section80U_Calc",), "80CCH": ("IncD.AnyOtherDeductions_Calc",)}
RESULT_CELLS = {
    "gross_total_income": "IncD.GrossTotIncome_New", "total_income": "IncD.TotalIncome_New",
    "income_taxed_at_slab_rates": "IncD.TotalIncome", "rebate_87A": "IncD.Rebate87A",
    "tax_after_rebate": "IncD.TaxPayableOnRebate", "cess": "IncD.EducationCess", "net_tax": "IncD.NetTaxLiability",
    "total_liability": "IncD.TotTaxPlusIntrstPay", "tax_payable": "IncD.BalTaxPayable", "refund": "IncD.RefundDue"}


def differences(book: Workbook, t, r: dict) -> dict:
    """Lines where the utility and `r`, one regime of our result for `t`, are not equal: {line: (utility, ours)}."""
    old = r["regime"] == "old"
    sheet = Sheet(book, {"BacValue": 2 if old else 1, "sheet1.DOB": t.date_of_birth.strftime("%d/%m/%Y")}
                  | _salary(t, old, r) | _houses(t, old) | _other_income(t) | _deductions(t, old, r) | _from_macros(r))
    salary, allowed = r["salary"], r["deductions_chapter_via"]
    house = sheet["IncD.IncomeHeadHouseProperty"]
    pairs = {
        "hra_exemption": (sheet["Sheet1.HRA"], salary["hra_exemption"]),
        "standard_deduction": (sheet["IncD.Deduction16ia"], salary["standard_deduction"]),
        "income_from_salary": (sheet["IncD.TotalHeadSalaries"], salary["income_from_salary"]),
        "income_from_house_property": (house if old else max(0, house), r["income_from_house_property"]),
        "income_from_other_sources": (sheet["IncD.IncomeFromOS"], r["other_sources"]["income_from_other_sources"]),
        "total_deductions": (sheet["IncD.TotalChapVIADeductions"], allowed["total_allowed"]),
        **{line: (sheet[cell], r[line]) for line, cell in RESULT_CELLS.items()}}
    # The utility caps every deduction at the income; the engine caps only their total. Level that first.
    income = max(0, r["gross_total_income"] - r["ltcg_112a_tax_free"])
    for section, cells in DEDUCTION_CELLS.items():
        pairs[section] = (min(sum(number(sheet[c]) for c in cells), income), min(allowed.get(section, 0), income))
    return {k: (int(number(u)), ours) for k, (u, ours) in pairs.items() if number(u) != ours}
