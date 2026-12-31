"""ITR-2 in the department's format. The larger schedules have modules of their own; here is the rest, and the two pages of totals."""
from prosperr.common import RULES
from prosperr.itr2.gains import capital_gains
from prosperr.itr2.models import Itr2Taxpayer

from . import person, salary, taxes
from .claims import claims
from .disclosures import assets, director_and_shares, exempt, foreign_assets
from .gains import crypto_periods, gains
from .house import houses
from .losses import SetOff, set_off, with_tables
from .needs import Needs
from .portal import Portal
from .sources import schedule_os, spread

PLACES = {"tan": "ScheduleTDS2.TDSOthThanSalaryDtls.TANOfDeductor", "name": "ScheduleTDS1.TDSonSalary.EmployerOrDeductorOrCollectDetl.EmployerOrDeductorOrCollecterName", "section": "ScheduleTDS2.TDSOthThanSalaryDtls.TDSSection",
          "pan": "ScheduleTDS3.TDS3onOthThanSalDtls.PANOfBuyerTenant", "head": "ScheduleTDS2.TDSOthThanSalaryDtls.HeadOfIncome"}
CODES = {"short_term_111A": "1A", "long_term_112A": "2A", "lottery": "5BB", "online_games": "5BBJ", "crypto": "5BBH"}  # Schedule SI


def build(n: Needs, p: Portal, t: Itr2Taxpayer, inputs: dict, r: dict, regime: str) -> dict:
    _refuse(n, t, r)
    old = regime == "old"
    periods = capital_gains(t.sales, t.withdrawn_exemptions, t.crypto_sales, t.is_resident, []).periods
    who = person.personal(n, p, "PartA_GEN1.PersonalInfo", inputs, {"Status": "I"})
    pay, homes = _salary(n, p, t, r, old), houses(n, p, t, old, "ScheduleHP.PropertyDetails")
    sold = gains(n, t, r, periods)
    off = set_off(n, p, t, r, sold, regime)
    crypto = r["tax_at_special_rates"].get("crypto", {}).get("income", 0)
    credit = taxes.credits(n, p, t.tds_tcs, PLACES)
    deductions, schedules = claims(n, t, r["deductions_chapter_via"], old, "80TTB" in r["deductions_chapter_via"] or t.date_of_birth.isoformat() <= "1966-04-01", "ScheduleVIA", r["gross_total_income"])
    return {
        "CreationInfo": person.creation(), "Form_ITR2": {"FormName": "ITR-2", "Description": "For Individuals and HUFs not having income from profits and gains of business or profession", "AssessmentYear": "2026", "SchemaVer": "Ver1.0", "FormVer": "Ver1.0"},
        "PartA_GEN1": {"PersonalInfo": who, "FilingStatus": {**person.filing(n, inputs, regime, r["gross_total_income"]), "ResidentialStatus": "RES", "ConditionsResStatus": _why_resident(n), "BenefitUs115HFlg": "N", "PortugeseCC5A": _shares_income(n, who), "FiiFpiFlag": "N", **director_and_shares(n, t)}},
        "ScheduleS": pay, "ScheduleHP": {"PropertyDetails": homes, "TotalIncomeChargeableUnHP": r["income_from_house_property"]} if homes else None,
        **with_tables(sold.schedules, off, spread(crypto, crypto_periods(t))), "ScheduleOS": schedule_os(n, t, r), **off.schedules, "ScheduleVIA": deductions, **schedules,
        "ScheduleSI": _special(r, sold.listed_bonds), "ScheduleEI": exempt(n, t), "ScheduleAL": assets(n, r["total_income"]),
        "PartB-TI": _income(r, off, crypto), "PartB_TTI": {**n.form.empty("PartB_TTI"), "ComputationOfTaxLiability": _tax(r), "TaxPaid": _paid(r, credit), "Refund": person.refund(n, p, "PartB_TTI.Refund", r["refund"], {"BankDtlsFlag": "Y"}), "AssetOutIndiaFlag": foreign_assets(n, t)},
        **_credit_schedules(credit), "ScheduleIT": _challans(n, p, inputs), "Verification": person.verification(n, p, who["PAN"])}


def _refuse(n: Needs, t: Itr2Taxpayer, r: dict) -> None:
    """What the calculator can work out but this file does not cover yet. Said plainly, so that nobody files a return with a part missing."""
    d = t.deductions
    for there, words in (
            (t.status == "huf", "Hindu undivided families"), (t.residence != "resident", "Persons who are not ordinary residents"),
            (bool(t.foreign_income), "Foreign income and tax paid abroad (Schedules FSI and TR)"),
            (bool(t.income_of_others), "Income of a spouse, child or other person (Schedule SPI)"), (bool(t.pass_through), "Income passed on by a fund or trust (Schedule PTI)"),
            (t.spouse_income_5a is not None, "Income shared under the Portuguese Civil Code (Schedule 5A)"), (bool(t.startup_shares.value_taxed_this_year or t.startup_shares.earlier_tax_now_due), "Start-up shares with tax put off"),
            (bool(t.minimum_tax_credits or d.section_80qqb or d.section_80rrb or r["minimum_tax"]["tax"]), "Minimum tax and its credit (Schedules AMT and AMTC)"), (bool(t.other_sources.treaty_income), "Income taxed under a treaty"),
            (t.tds_details is not None, "TDS that belongs to another year or person"), (t.late_loss_allowed, "Losses allowed by an order u/s 119(2)(b)")):
        if there:
            n.cannot.append(words)


def _shares_income(n: Needs, who: dict) -> str | None:
    """The Portuguese Civil Code holds in Goa, Dadra and Nagar Haveli, and Daman and Diu. The case has no such income if it came this far, but only the user knows if it should."""
    if who["Address"]["StateCode"] not in ("07", "08", "10"):
        return "N"
    answer = n.ask("person.goa", "Married under the Portuguese Civil Code (Goa, Dadra and Nagar Haveli, Daman and Diu)?", "PartA_GEN1.FilingStatus.PortugeseCC5A", group=person.GROUP)
    if answer == "Y":
        n.cannot.append("Income shared under the Portuguese Civil Code (Schedule 5A)")
    return answer


def _why_resident(n: Needs) -> str | None:
    at = "PartA_GEN1.FilingStatus.ConditionsResStatus"
    choices = {k: v for k, v in n.form.place(at).choices.items() if k in ("1", "2", "8", "9")}  # the others are for people who are not ordinary residents
    return n.ask("person.resident", "Why a resident of India?", at, group=person.GROUP, choices=choices)


def _salary(n: Needs, p: Portal, t: Itr2Taxpayer, r: dict, old: bool) -> dict | None:
    if not t.salaries:
        return None
    s, at, rows = r["salary"], "ScheduleS.Salaries", []
    for i, (e, x) in enumerate(zip(salary.employers(n, p, t), t.salaries)):
        def ask(key: str, label: str, place: str, have=None, i=i, e=e):
            return n.ask(f"{e.key}.{key}", f"Employer {i + 1}: {label}", f"{at}.{place}", have, group=salary.GROUP)
        have, where = e.have, e.have.get("addressDetail") or {}
        rows.append({
            "NameOfEmployer": ask("name", "name", "NameOfEmployer", have.get("nameOfEmployer")), "NatureOfEmployment": salary.category(n, e.key, x.employer_category, f"{at}.NatureOfEmployment"),
            "TANofEmployer": ask("tan", "TAN", "TANofEmployer", have.get("tanOfEmployer")),
            "AddressDetail": {"AddrDetail": ask("address", "address", "AddressDetail.AddrDetail", where.get("addDetail")), "CityOrTownOrDistrict": ask("city", "city or district", "AddressDetail.CityOrTownOrDistrict", where.get("cityOrTownOrDistrict")),
                              "StateCode": ask("state", "state", "AddressDetail.StateCode", where.get("stateCode")), "PinCode": ask("pin", "PIN code", "AddressDetail.PinCode", where.get("pinCode"))},
            "Salarys": {"GrossSalary": e.gross, "Salary": e.salary, "ValueOfPerquisites": e.perquisites, "ProfitsinLieuOfSalary": e.profits, "IncomeNotified89A": 0, "IncomeNotifiedOther89A": 0,
                        **{place: salary.nature(n, e, i, f"{at}.Salarys.{place}", *more) for place, more in salary.NATURE.items()}}})
    exempt_rows = salary.exempt(n, t, s, old, "ScheduleS.AllwncExemptUs10.AllwncExemptUs10Dtls.SalNatureDesc")
    off = s["hra_exemption"] + s["other_exempt_allowances"]
    return {"Salaries": rows, "TotalGrossSalary": s["gross_salary"], "AllwncExtentExemptUs10": off, "AllwncExemptUs10": {"AllwncExemptUs10Dtls": exempt_rows}, "Section10_13A": salary.rent_table(n, t, s),
            "NetSalary": s["gross_salary"] - off, "DeductionUS16": s["standard_deduction"] + s["entertainment_allowance"] + s["professional_tax"], "DeductionUnderSection16ia": s["standard_deduction"],
            "EntertainmntalwncUs16ii": s["entertainment_allowance"], "ProfessionalTaxUs16iii": s["professional_tax"], "TotIncUnderHeadSalaries": s["income_from_salary"]}


def _special(r: dict, listed_bonds: int) -> dict | None:
    rows = []

    def add(code: str, name: str, income: int, tax: int) -> None:
        rate = RULES["special_rates"][name]["percent"]
        rows.append({"SecCode": code, "SplRatePercent": int(rate) if float(rate).is_integer() else rate, "SplRateInc": income, "SplRateIncTax": tax})
    for name, x in r["tax_at_special_rates"].items():
        if name in CODES:
            add(CODES[name], name, x["income"], x["tax"])
        elif name == "long_term_112":  # listed securities have a code of their own within it
            bonds = min(x["income"], max(0, listed_bonds))
            tax = min(x["tax"], (min(bonds, x["taxable"]) * 125 + 500) // 1000)
            tax = x["tax"] if bonds == x["income"] else tax
            for code, income, part in (("21", x["income"] - bonds, x["tax"] - tax), ("22", bonds, tax)):
                if income:
                    add(code, name, income, part)
    return {"SplCodeRateTax": rows, "TotSplRateInc": sum(x["SplRateInc"] for x in rows), "TotSplRateIncTax": sum(x["SplRateIncTax"] for x in rows)} if rows else None


def _income(r: dict, off: SetOff, crypto: int) -> dict:
    g, special = off.after_gains, r["tax_at_special_rates"]
    pay, house, horses = r["salary"]["income_from_salary"], max(0, r["income_from_house_property"]), max(0, r["race_horses"])
    other, flat = max(0, r["other_sources"]["income_from_other_sources"]), sum(special.get(k, {}).get("income", 0) for k in ("lottery", "online_games"))
    short, total_gains = g["20"] + g["slab"], sum(g.values()) + crypto
    total = pay + house + total_gains + other + flat + horses
    at_flat_rates, farm = sum(x["income"] for x in special.values()), r["agricultural_income_for_rate"]
    farm = farm if farm > RULES["agricultural_income_limit"] else 0  # as the utility shows it; Schedule EI has the whole
    return {"Salaries": pay, "IncomeFromHP": house,
            "CapGain": {"ShortTerm": {"ShortTerm20Per": g["20"], "ShortTerm30Per": 0, "ShortTermAppRate": g["slab"], "ShortTermSplRateDTAA": 0, "TotalShortTerm": short},
                        "LongTerm": {"LongTerm12_5Per": g["12.5"], "LongTermSplRateDTAA": 0, "TotalLongTerm": g["12.5"]}, "ShortTermLongTermTotal": short + g["12.5"], "CapGains30Per115BBH": crypto, "TotalCapGains": total_gains},
            "IncFromOS": {"OtherSrcThanOwnRaceHorse": other, "IncChargblSplRate": flat, "FromOwnRaceHorse": horses, "TotIncFromOS": other + flat + horses}, "TotalTI": total, "CurrentYearLoss": off.this_year,
            "BalanceAfterSetoffLosses": total - off.this_year, "BroughtFwdLossesSetoff": off.earlier, "GrossTotalIncome": r["gross_total_income"], "IncChargeTaxSplRate111A112": at_flat_rates,
            "DeductionsUnderScheduleVIA": r["deductions_chapter_via"]["total_allowed"], "TotalIncome": r["total_income"], "IncChargeableTaxSplRates": at_flat_rates, "NetAgricultureIncomeOrOtherIncomeForRate": farm,
            "AggregateIncome": max(0, r["total_income"] - at_flat_rates) + farm if r["tax_at_slab_rates"] else 0, "LossesOfCurrentYearCarriedFwd": off.carried, "DeemedIncomeUs115JC": 0}


def _tax(r: dict) -> dict:
    special, gross = sum(x["tax"] for x in r["tax_at_special_rates"].values()), r["tax_with_cess"]
    interest = {"IntrstPayUs234A": r["interest_234A"], "IntrstPayUs234B": r["interest_234B"], "IntrstPayUs234C": r["interest_234C"], "LateFilingFee234F": r["fee_234F"]}
    return {
        "TaxPayableOnTI": {"TaxAtNormalRatesOnAggrInc": r["tax_at_slab_rates"], "TaxAtSpecialRates": special, "RebateOnAgriInc": r["relief_on_agricultural_income"], "TaxPayableOnTotInc": r["tax_after_rebate"] + r["rebate_87A"]},
        "Rebate87A": r["rebate_87A"], "TaxPayableOnRebate": r["tax_after_rebate"], "Surcharge25ofSI": 0, "SurchargeOnAboveCrore": r["surcharge"], "Surcharge25ofSIBeforeMarginal": 0, "SurchargeOnAboveCroreBeforeMarginal": r["surcharge_before_relief"],
        "TotalSurcharge": r["surcharge"], "EducationCess": r["cess"], "GrossTaxLiability": gross, "GrossTaxPayable": gross, "GrossTaxPay": {"TaxInc17": gross, "TaxDeferred17": 0, "TaxDeferredPayableCY": 0}, "CreditUS115JD": 0,
        "TaxPayAfterCreditUs115JD": gross, "TaxRelief": {"Section89": r["relief_89"], "Section90": 0, "Section91": 0, "TotTaxRelief": r["relief_89"]}, "NetTaxLiability": r["net_tax"],
        "IntrstPay": {**interest, "TotalIntrstPay": sum(interest.values())}, "AggregateTaxInterestLiability": r["total_liability"]}


def _paid(r: dict, credit: taxes.Credits) -> dict:
    parts = {"AdvanceTax": r["advance_tax"], "TDS": credit.tds, "TCS": credit.collected, "SelfAssessmentTax": r["self_assessment_tax"]}
    return {"TaxesPaid": {**parts, "TotalTaxesPaid": sum(parts.values())}, "BalTaxPayable": r["tax_payable"]}


def _credit_schedules(c: taxes.Credits) -> dict:
    def row(x: dict, who: dict) -> dict:
        own = {"TaxDeductedOwnHands": x["tax"], "TaxClaimedOwnHands": x["tax"]}
        return {"TDSCreditName": "S", **who, "TDSSection": x["section"], "TaxDeductCreditDtls": own, "GrossAmount": x["gross"], "HeadOfIncome": x["head"], "AmtCarriedFwd": 0}
    return {
        "ScheduleTDS1": {"TDSonSalary": [{"EmployerOrDeductorOrCollectDetl": {"TAN": x["tan"], "EmployerOrDeductorOrCollecterName": x["name"]}, "IncChrgSal": x["income"], "TotalTDSSal": x["tax"]} for x in c.salary],
                         "TotalTDSonSalaries": sum(x["tax"] for x in c.salary)} if c.salary else None,
        "ScheduleTDS2": {"TDSOthThanSalaryDtls": [row(x, {"TANOfDeductor": x["tan"]}) for x in c.other], "TotalTDSonOthThanSals": sum(x["tax"] for x in c.other)} if c.other else None,
        "ScheduleTDS3": {"TDS3onOthThanSalDtls": [row(x, {"PANOfBuyerTenant": x["pan"]}) for x in c.buyer], "TotalTDS3OnOthThanSal": sum(x["tax"] for x in c.buyer)} if c.buyer else None,
        "ScheduleTCS": {"TCS": [{"TCSCreditOwner": "1", "EmployerOrDeductorOrCollectTAN": x["tan"], "TCSCurrFYDtls": {"TCSAmtCollOwnHand": x["tax"]}, "TCSClaimedThisYearDtls": {"TCSAmtCollOwnHand": x["tax"]}, "AmtCarriedFwd": 0} for x in c.tcs],
                        "TotalSchTCS": c.collected} if c.tcs else None}


def _challans(n: Needs, p: Portal, inputs: dict) -> dict | None:
    rows = taxes.challans(n, p, inputs, "ScheduleIT.TaxPayment")
    return {"TaxPayment": rows, "TotalTaxPayments": sum(x["Amt"] for x in rows)} if rows else None


