"""ITR-3 in the department's format: ITR-2's schedules with other names in places, and the business beside them."""
from datetime import date

from prosperr.itr2.gains import capital_gains
from prosperr.itr3.models import Itr3Taxpayer

from . import itr3_names, person
from .accounts import accounts, balance_sheet
from .business_general import audit, businesses, firms, presumed, presumptive_codes, quantities
from .business_losses import Head, unused_depreciation
from .claims import claims
from .depreciation import schedules as depreciation_schedules
from .disclosures import assets, director_and_shares, exempt, foreign_assets
from .gains import crypto_periods, gains
from .house import houses
from .itr2 import PLACES, _challans, _credit_schedules, _income, _paid, _refuse, _salary, _shares_income, _special, _tax, _why_resident
from .losses import set_off, with_tables
from .needs import Needs
from .portal import Portal
from .presumptive import fees, turnover, vehicles
from .profit_schedule import Profit, other_information, profit_schedule
from .regime_form import large_receipts, option
from .sources import schedule_os, spread
from .sums import at
from . import taxes

STATUS = "PartA_GEN1.FilingStatus"
DUE = {"2026-08-31": "2026-08-31", "2026-11-21": "2026-10-31", "2026-11-30": "2026-11-30"}  # the format names the audit date before it was extended


def build(n: Needs, p: Portal, t: Itr3Taxpayer, inputs: dict, r: dict, regime: str) -> dict:
    _refuse(n, t, r)
    _refuse_business(n, t, r)
    old, crypto = regime == "old", r["tax_at_special_rates"].get("crypto", {}).get("income", 0)
    who = person.personal(n, p, "PartA_GEN1.PersonalInfo", inputs, {"Status": "I"})
    pay, homes = _salary(n, p, t, r, old), houses(n, p, t, old, "ScheduleHP.PropertyDetails")

    audited = bool([x for x in r["audit_needed"] if "s.44A" in x])
    a = accounts(n, t, audited)
    trades = presumed(n, t, turnover, fees, vehicles)
    blocks, depreciation = depreciation_schedules(n, t, regime)
    oi = other_information(n, t, date.fromisoformat(r["due_date"]), a.stock) if t.businesses else None
    profit = profit_schedule(n, t, r, a, depreciation, oi)
    share, partner = firms(n, t)
    sources = schedule_os(n, t, r)
    n.case += _mismatches(t, profit, at(sources, "IncOthThanOwnRaceHorse.GrossIncChrgblTaxAtAppRate"))

    sold = gains(n, t, r, capital_gains(t.sales, t.withdrawn_exemptions, t.crypto_sales, t.is_resident, []).periods)
    if (booked := profit.schedule["BusinessIncOthThanSpec"]["IncRecCredPLOthHeadDtls"]["CapitalGains"]) > sum(max(0, x) for x in sold.buckets.values()):
        n.notes.append(f"The accounts show gains of Rs {booked} on investments, more than the gains taxed under capital gains. That can be right, but the portal may ask about it (rule 242)")
    in_head = profit.schedule["BusSetoffCurrYr"]["TotLossSetOffOnBus"]
    head = Head(profit.ordinary, profit.speculation, in_head)
    off = set_off(n, p, t, r, sold, regime, head)
    credit = taxes.credits(n, p, t.tds_tcs, PLACES)
    deductions, schedules = claims(n, t, r["deductions_chapter_via"], old, "80TTB" in r["deductions_chapter_via"] or t.date_of_birth.isoformat() <= "1966-04-01", "ScheduleVIA",
                                   r["gross_total_income"] - sum(x["income"] for x in r["tax_at_special_rates"].values()))
    deductions = itr3_names.deductions(deductions)
    general = businesses(n, t)
    general["NatureOfBusiness"] += presumptive_codes(trades)
    exempt_rows = _exempt(n, t)
    if profit.exempt_in_books > (exempt_rows or {}).get("TotalExemptInc", 0) + sum(f.share_of_profit for f in t.firms):
        n.case.append("The accounts of a business hold more exempt income than the return shows: enter it under Exempt income too (portal rule 292)")
    return {
        "CreationInfo": person.creation(), "Form_ITR3": {"FormName": "ITR-3", "Description": "For persons with income from a business or profession", "AssessmentYear": "2026", "SchemaVer": "Ver1.0", "FormVer": "Ver1.0"},
        "PartA_GEN1": {"PersonalInfo": who, "FilingStatus": {**_filing(n, t, inputs, r, regime), "ResidentialStatus": "RES", "ConditionsResStatus": _why_resident(n), "BenefitUs115HFlg": "N", "PortugeseCC5A": _shares_income(n, who), "ForeignExchangeFlag": "N", "FiiFpiFlag": "N",
                                                             **director_and_shares(n, t), **partner}},
        "PartA_GEN2": {"AuditInfo": audit(n, t, r), "NatOfBus": general}, "PARTA_BS": balance_sheet(n, a.any_books, a.without_books_kept or bool(trades)), "TradingAccount": a.trading, "PARTA_PL": {**a.profit_and_loss, **trades}, "PARTA_OI": oi,
        "PARTA_QD": quantities(n, any(b.kind == "business" for b in t.businesses), audited), "ITR3ScheduleBP": profit.schedule, **blocks, "ITR3ScheduleUD": unused_depreciation(t, r, regime), "ScheduleIF": share,
        "ScheduleS": pay, "ScheduleHP": {"PropertyDetails": homes, "TotalIncomeChargeableUnHP": r["income_from_house_property"]} if homes else None,
        **itr3_names.gains(with_tables(sold.schedules, off, spread(crypto, crypto_periods(t)))), "ScheduleOS": itr3_names.sources(sources), **off.schedules, "ScheduleVIA": deductions, **schedules,
        "ScheduleSI": _special(r, sold.listed_bonds), "ScheduleEI": exempt_rows, "ScheduleAL": _assets(n, t, share, r["total_income"]),
        "PartB-TI": _with_business(_income(r, off, crypto), head, deductions["DeductUndChapVIA"]),
        "PartB_TTI": {**n.form.empty("PartB_TTI"), "ComputationOfTaxLiability": itr3_names.tax(_tax(r)), "TaxPaid": _paid(r, credit), "Refund": person.refund(n, p, "PartB_TTI.Refund", r["refund"], {"BankDtlsFlag": "Y"}), "AssetOutIndiaFlag": foreign_assets(n, t)},
        **_credit_schedules(credit), "ScheduleIT": _challans(n, p, inputs), "Verification": {**person.verification(n, p, who["PAN"]), "Date": date.today().isoformat()}}


def _refuse_business(n: Needs, t: Itr3Taxpayer, r: dict) -> None:
    b, a = t.businesses, t.audit
    for there, words in (
            (any(x.kind == "specified" for x in b) or bool(t.specified_losses_brought_forward), "Specified businesses (s.35AD)"), (bool(t.non_resident_businesses), "Businesses of non-residents"),
            (bool(t.association_shares), "Shares in an association of persons"), (bool(t.closed_businesses), "Money from a business that has closed"),
            (bool(t.sez_units or t.unit_profits or t.new_employees), "Deductions for units, exports and new employees (s.10AA, 80-IA to 80-IE, 80JJA and 80JJAA)"),
            (bool(t.money_kept_abroad or t.ifsc_unit_income or a.transfer_pricing_report or any(x.added_income.arms_length_increase for x in b)), "Dealings with related parties abroad (transfer pricing) and units in an IFSC"),
            (any(x.crop or x.own_farm_produce_used for x in b), "Income that is partly from farming (Rules 7 to 8)"), (any(x.head_office_expenses for x in b), "Head office expenses"), (any(x.power_assets for x in b), "Assets of power producers"),
            (any(x.also_allowed.tea_coffee_rubber_deposit or x.also_allowed.site_restoration_deposit or x.added_income.withdrawn_from_special_accounts for x in b), "Special deposit accounts (s.33AB and 33ABA)"),
            (any(x.also_allowed.research or x.also_allowed.spread for x in b), "Expenses on research, and expenses spread over years (Schedule ESR)"),
            (any(x.also_allowed.accounting_standards or x.added_income.accounting_standards for x in b), "Changes under the Income Computation and Disclosure Standards (Schedule ICDS)"),
            (any(x.kind == "speculation" and (x.taxed_elsewhere != type(x.taxed_elsewhere)() or x.depreciation_in_books or x.asset_blocks) for x in b), "Depreciation, or income of other heads, in the accounts of a speculation business"),
            (bool(r["business"]["depreciation_not_absorbed"]), "Depreciation of the year that is more than the profit: the portal adds it to the business loss, which expires after eight years, while the Act lets it be used without a time limit"),
            (a.spouse_5a_firm_is_audited or a.less_than_44bb or a.royalty_through_office_in_india or any(f.firm_has_transfer_pricing_report for f in t.firms), "Audits of a spouse's firm, of non-residents, or on transfer pricing")):
        if there:
            n.cannot.append(words)


def _filing(n: Needs, t: Itr3Taxpayer, inputs: dict, r: dict, regime: str) -> dict:
    earns, due, p = t.earns_business_income, r["due_date"], t.presumptive
    chosen = {"IncFrmBusOrProf": "Y", **option(n, t.regime_option, regime, due, STATUS)} if earns else {"IncFrmBusOrProf": "N", "OptOldRegimeCurrAY": "Y" if regime == "old" else "N"}  # rules 39 and 40
    traded = sum(b.turnover for b in (*t.businesses, *p.businesses) if getattr(b, "kind", "business") != "profession")
    earned = sum(b.turnover for b in t.businesses if b.kind == "profession") + sum(x.receipts for x in p.professions)
    out = person.filing(n, inputs, regime, r["gross_total_income"], {"due": due, "regime": chosen, "receipts": large_receipts(traded, earned)})
    if due not in DUE:
        n.cannot.append("ITR-3 is for income from a business, a profession or a firm, and this case has none: use ITR-2")
    return {**out, "ItrFilingDueDate": DUE.get(due)}


def _mismatches(t: Itr3Taxpayer, p: Profit, from_sources: int) -> list[str]:
    """Income taken off the profit has to stand under its own head (portal rules 241 to 243 and 282)."""
    income = p.schedule["BusinessIncOthThanSpec"]["IncRecCredPLOthHeadDtls"]
    offered = {"Salary": sum(s.gross_salary for s in t.salaries), "HouseProperty": sum(h.annual_rent + h.arrears_of_rent_received for h in t.house_properties), "OtherSources": from_sources}
    words = {"Salary": "salary", "HouseProperty": "house property", "OtherSources": "other sources"}
    return [f"Rs {income[k]} in the accounts of a business belongs to {words[k]}, but the case has only Rs {max(0, have)} there. Enter it under its own head too" for k, have in offered.items() if income[k] > max(0, have)]


def _exempt(n: Needs, t: Itr3Taxpayer) -> dict | None:
    out = exempt(n, t)
    return {k: v for k, v in out.items() if k != "IncNotChrgblToTax"} if out else None


def _assets(n: Needs, t: Itr3Taxpayer, share: dict | None, income: int) -> dict | None:
    """With the partner's capital in each firm, which has a table of its own."""
    out = assets(n, income)
    if not out:
        return None
    rows, at = [], "ScheduleAL.InterestHeldInaAsset.AddressAL"
    for i, x in enumerate((share or {}).get("PartnerFirmDetails", [])):
        def ask(key: str, label: str, place: str, i=i, x=x):
            return n.ask(f"firm.{i}.{key}", f"{x['FirmName']}: {label}", f"{at}.{place}", group="Firms")
        rows.append({"NameOfFirm": x["FirmName"], "PanOfFirm": x["FirmPAN"], "AssesseInvestment": max(0, x["FirmCapBalOn31Mar"] or 0),
                     "AddressAL": {"ResidenceNo": ask("house", "office number of its address", "ResidenceNo"), "LocalityOrArea": ask("area", "area", "LocalityOrArea"), "CityOrTownOrDistrict": ask("city", "city or district", "CityOrTownOrDistrict"),
                                   "StateCode": ask("state", "state", "StateCode"), "CountryCode": ask("country", "country", "CountryCode"), "PinCode": ask("pin", "PIN code", "PinCode")}})
    return {**out, "InterstAOPFlag": "Y" if rows else "N", "InterestHeldInaAsset": rows}


def _with_business(i: dict, head: Head, allowed: dict) -> dict:
    """Part B-TI with the business head, and the deductions split by part."""
    income = head.income
    total = sum(income.values())
    out = {k: v for k, v in i.items() if k != "DeductionsUnderScheduleVIA"}
    return {**out, "ProfBusGain": {"ProfGainNoSpecBus": income["BusProfExclSpecProf"], "ProfGainSpecBus": income["SpeculativeInc"], "ProfGainSpecifiedBus": 0, "ProfIncome115BBF": 0, "TotProfBusGain": total},
            "TotalTI": i["TotalTI"] + total, "BalanceAfterSetoffLosses": i["BalanceAfterSetoffLosses"] + total,
            "DeductionsUndSchVIADtl": {"PartBchapterVIA": allowed["TotPartBchapterVIA"] + allowed["TotPartCAandDchapterVIA"], "PartCchapterVIA": 0, "TotDeductUndSchVIA": allowed["TotalChapVIADeductions"]}, "DeductionsUnder10Aor10AA": 0}
