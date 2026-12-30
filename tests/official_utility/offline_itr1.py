"""Types one of our ITR-1 taxpayers into the department's offline utility and lines up the results."""
from prosperr.income import self_occupied_interest
from prosperr.tax import age_during_year

PERSON, INCOME, VIA = "Personal_Information.", "Gross_Total_Income.ITR1_IncomeDeductions.", "Total_Deductions.ScheduleVIA."
SALARY, OTHER, TAX = INCOME + "Income_From_Salary.", INCOME + "Income_From_OS.", "Total_Tax_Liability.Computatin_of_Tax."
LINES = {
    "income_from_salary": SALARY + "IncomeFromSal", "income_from_house_property": INCOME + "Income_From_HP.TotalIncomeChargeableUnHP",
    "income_from_other_sources": OTHER + "IncomeOthSrc", "gross_total_income": INCOME + "Group.GrossTotIncomeIncLTCG112A",
    "total_deductions": "Total_Deductions.TotChapVIADeduct.DeductUndChapVIA.TotalChapVIADeductions",
    "total_income": "Total_Tax_Liability.Computation_of_Income.TotalIncome", "tax_at_slab_rates": TAX + "Tax_Pay_Tot_Inc.TotalTaxPayable",
    "rebate_87A": TAX + "Rebate87A", "tax_after_rebate": TAX + "TaxPayableOnRebate", "cess": TAX + "EducationCess", "net_tax": TAX + "NetTaxLiability"}
DEDUCTIONS = {name: [f"{VIA}Sec{x}.SysSection{x}" for x in fields] for name, fields in {
    "80CCD(1B)": ["80CCD1B"], "80D": ["80D"], "80DD": ["80DD"],
    "80DDB": ["80DDB"], "80E": ["80E"], "80EE": ["80EE"], "80EEA": ["80EEA"], "80EEB": ["80EEB"], "80G": ["80G"], "80GG": ["80GG"], "80GGA": ["80GGA"],
    "80GGC": ["80GGC"], "80TTA": ["80TTA"], "80TTB": ["80TTB"], "80U": ["80U"], "80CCH": ["80CCH"]}.items()} | {
    "80C/80CCC/80CCD(1)": [VIA + "Sec80C.SysSection80C", VIA + "Sec80CCD1.SysSection80CCDEmployeeOrSE"],
    "80CCD(2)": [VIA + "Sec80CCD2.SysSection80CCDEmployer"]}
EMPLOYER = dict(central_government="CGOV", state_government="SGOV", psu="PSU", other="OTH", pensioner="PEO")
DISABILITY = dict(none=0, disability="1", severe="2")


def _salary(t, r, old: bool) -> dict:
    if not t.salaries:
        return {PERSON + "EmployerCategory": "NA", SALARY + "ScheduleEA10_13A": {}}
    s = t.salaries[0]
    allowances = [{"SalNatureDesc": "OTH", "SalOthAmount": s.exempt_allowances_both_regimes + (s.other_exempt_allowances_old_regime_only if old else 0)}]
    if old and s.hra_received:
        allowances.append({"SalNatureDesc": "10(13A)", "SalOthAmount": r["salary"]["hra_exemption"]})
    return {PERSON + "EmployerCategory": EMPLOYER[s.employer_category], SALARY + "Salary": s.gross_salary, SALARY + "AllwncExemptUs10Dtls": allowances,
            SALARY + "ProfessionalTaxUs16iii": s.professional_tax, SALARY + "EntertainmentAlw16ii": r["salary"].get("entertainment_allowance", 0) if old else 0,
            SALARY + "ScheduleEA10_13A": {"ActlHRARecv": s.hra_received, "ActlRentPaid": s.rent_paid, "BasicSalary": s.basic_plus_da, "DearnessAllwnc": 0,
                                          "Sal40Or50Per": (s.basic_plus_da * (50 if s.metro else 40) + 50) // 100}}


def _houses(t, old: bool) -> list:
    rows, room = [], self_occupied_interest(t) if old else 0  # the limit for interest on homes the owner lives in
    for h in t.house_properties:
        own = h.kind == "self_occupied"
        interest = min(room, h.loan_interest) if own else h.loan_interest
        room -= interest if own else 0
        arrears = h.arrears_of_rent_received - (h.arrears_of_rent_received * 30 + 50) // 100  # typed after the 30% off, s.25A
        rows.append({"IfLetOut": "S" if own else "L", "PropCoOwnedFlg": "NO", "Rentdetails": {
            "AnnualLetableValue": h.annual_rent, "RentNotRealized": h.unrealised_rent, "LocalTaxes": h.municipal_taxes_paid,
            "ArrearsUnrealizedRentRcvd": arrears, "ScheduleUs24B": {"ScheduleUs24BDtls": [{"InterestUs24B": interest}]}}})
    return rows


def _other_sources(o, old: bool) -> list:
    def row(kind, amount):
        return {"OthSrcNatureDesc": kind, "OthSrcOthAmount": amount}
    periods = dict.fromkeys(("Upto15Of9", "Up16Of9To15Of12", "Up16Of12To15Of3", "Up16Of3To31Of3"), 0)
    return [row("SAV", o.savings_interest), row("IFD", o.deposit_interest), row("OTH", o.other),
            row("DIV", o.dividend) | {"DividendInc": {"DateRange": {"Upto15Of6": o.dividend, **periods}}},
            row("FAP", o.family_pension) | {"DeductionUs57iia_Dummy1": min(round(o.family_pension / 3), 15000 if old else 25000)}]


def _old_regime_deductions(t, allowed: dict) -> dict:
    d = t.deductions
    senior = d.self_family_has_senior or getattr(t, "status", "individual") == "individual" and age_during_year(t.date_of_birth) >= 60
    health = VIA + "Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth."
    gifts = (("100N", d.donations_80g_100_no_limit), ("50N", d.donations_80g_50_no_limit), ("100Y", d.donations_80g_100_with_limit),
             ("50Y", d.donations_80g_50_with_limit))
    return {
        health + "SeniorCitizenFlag": "Y" if senior else "N", health + "ParentsSeniorCitizenFlag": "Y" if d.parents_senior else "N",
        health + ("Sec80DSelfFamSrCtznHIDtls" if senior else "Sec80DSelfFamHIDtls") + ".Sch80DInsDtls": [{"HealthInsAmt": d.section_80d_self_family}],
        health + ("Sec80DParentsSrCtznHIDtls" if d.parents_senior else "Sec80DParentsHIDtls") + ".Sch80DInsDtls": [{"HealthInsAmt": d.section_80d_parents}],
        VIA + "Sec80DD.Schedule80DD.NatureOfDisability": DISABILITY[d.section_80dd], VIA + "Sec80U.Schedule80U.NatureOfDisability": DISABILITY[d.section_80u],
        VIA + "Sec80DDB.Section80DDBUsrType": "2" if d.section_80ddb_patient_senior else "1",
        VIA + "Sec80EE.Schedule80EE.Schedule80EEDtls": [{"InterestPaid": d.section_80ee if "80EE" in allowed else 0}],
        VIA + "Sec80EEA.Schedule80EEA.Schedule80EEADtls": [{"InterestPaid": d.section_80eea if "80EEA" in allowed else 0}],
        VIA + "Sec80EEB.Schedule80EEB.Schedule80EEBDtls": [{"InterestPaid": d.section_80eeb}],
        VIA + "Sec80G.Schedule80GAllinOne.DoneeWithPan": [
            {"DonationType_Dummy1": k, "DonationType": k, "GrpAmt": {"DonationAmtCash": 0, "DonationAmtOtherMode": amount}} for k, amount in gifts],
        VIA + "Sec80GG.UsrSection80GG": allowed.get("80GG", 0),
        VIA + "Sec80GGA.Schedule80GGACust.Schedule80GGATable.DonationDtlsSciRsrchRuralDev": [{"Grp2": {"DonationAmtOtherMode": allowed.get("80GGA", 0)}}],
        VIA + "Sec80GGC.Schedule80GGC.Schedule80GGCDetails": [{"ContributionAmountGrp": {"DonationAmtOtherMode": d.section_80ggc}}]}


def case(t, r) -> dict:
    old, d, o = r["regime"] == "old", t.deductions, t.other_sources
    data = {PERSON + "Profile.DOB": str(t.date_of_birth), PERSON + "FilingStatus.OptOutNewTaxRegime": "Y" if old else "N",
            PERSON + "FilingStatus.ReturnFileSec": 11, INCOME + "Income_From_HP.PropertyDetails": _houses(t, old),
            OTHER + "OthersIncDtlsOthSrc": _other_sources(o, old), INCOME + "LTCG112A.TotSaleCnsdrn": t.ltcg_112a, INCOME + "LTCG112A.TotCstAcqisn": 0,
            TAX + "Section89": r["relief_89"]} | _salary(t, r, old)
    if old:
        data |= _old_regime_deductions(t, r["deductions_chapter_via"])
    remembered = {"Sec80CCD2": sum(s.employer_nps_80ccd2 for s in t.salaries), "Sec80CCH": d.section_80cch_government + (d.section_80cch if old else 0),
                  "Sec80C": d.section_80c, "Sec80CCC": 0, "Sec80CCD1": d.section_80ccd1, "Sec80CCD1B": d.section_80ccd1b, "Sec80DDB": d.section_80ddb,
                  "Sec80E": d.section_80e, "Sec80TTA": o.savings_interest, "Sec80TTB": o.savings_interest + o.deposit_interest}
    return {"form": "itr1", "filed": str(t.filing_date), "data": data, "remembered": remembered,
            "want": [*LINES.values(), *(field for fields in DEDUCTIONS.values() for field in fields)]}


def differences(r, u: dict) -> dict:
    """{line: (ours, the utility's)} where they are more than Rs 12 apart: a deduction of 0.5 that the utility
    does not round can move total income, which is in tens, by Rs 10."""
    allowed = r["deductions_chapter_via"]
    ours = {line: r[line] for line in LINES if line in r} | {
        "income_from_salary": r["salary"]["income_from_salary"], "income_from_other_sources": r["other_sources"]["income_from_other_sources"],
        "total_deductions": allowed["total_allowed"]}
    theirs = {line: u[field] for line, field in LINES.items()}
    if r["regime"] == "new":  # it shows the loss on a house, and leaves it out of the total
        theirs["income_from_house_property"] = max(0, theirs["income_from_house_property"])
    most = max(0, r["gross_total_income"] - r["ltcg_112a_tax_free"])  # each deduction is limited to the income only in the total
    for name, fields in DEDUCTIONS.items():
        ours[name], theirs[name] = min(allowed.get(name, 0), most), min(sum(u[f] for f in fields), most)
    return {line: (ours[line], theirs[line]) for line in ours if abs(ours[line] - theirs[line]) > 12}
