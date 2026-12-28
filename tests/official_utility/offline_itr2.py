"""Types one of our ITR-2 taxpayers into the department's offline utility and lines up the results. It gets the sales, rent, interest and
earlier losses themselves, and works out every head, the loss set-off, total income and tax."""
from datetime import date

from .itr2_special import cells

GEN, GAINS, OTHER, VIA = "PartA_GEN1.", "ScheduleCGFor23.", "ScheduleOS.IncOthThanOwnRaceHorse.", "ScheduleVIA.UsrDeductUndChapVIA."
SHORT, LONG = GAINS + "ShortTermCapGainFor23.", GAINS + "LongTermCapGain23."
INCOME, TAX = "PartB_TI.", "PartB_TTI.ComputationOfTaxLiability."
LINES = {
    "income_from_salary": INCOME + "Salaries", "income_from_house_property": "ScheduleHP.TotalIncomeChargeableUnHP",
    "income_from_other_sources": OTHER + "BalanceNoRaceHorse", "tax_on_old_land_ignored": LONG + "SaleofLandBuild.TotalExcessTax",
    "gross_total_income": INCOME + "GrossTotalIncome", "total_deductions": INCOME + "DeductionsUnderScheduleVIA", "total_income": INCOME + "TotalIncome",
    "tax_at_slab_rates": TAX + "TaxPayableOnTI.TaxAtNormalRatesOnAggrInc", "tax_at_special_rates": TAX + "TaxPayableOnTI.TaxAtSpecialRates",
    "relief_on_agricultural_income": TAX + "TaxPayableOnTI.RebateOnAgriInc", "rebate_87A": TAX + "Rebate87A", "tax_after_rebate": TAX + "TaxPayableOnRebate",
    "house_loss_left": "ScheduleCFL.CurrentAYloss.LossSummaryDetail.TotalHPPTILossCF", "surcharge": TAX + "TotalSurcharge", "cess": TAX + "EducationCess",
    "minimum_tax": "PartB_TTI.TotalTaxPayablDeemedTotInc", "startup_share_tax_put_off": TAX + "GrossTaxPay.TaxDeferred17", "net_tax": TAX + "NetTaxLiability"}
AFTER_SURCHARGE = ("surcharge", "cess", "minimum_tax", "startup_share_tax_put_off", "net_tax")

STATUS = {"resident": "RES", "not_ordinarily_resident": "NOR", "non_resident": "NRI"}
FLAT_RATE = {
    "patent": "5BBF", "carbon_credits": "5BBG", "gdr_dividend": "5ACA1a", "dividend_115A": "5A1ai", "dividend_ifsc": "5A1aA",
    "interest_foreign_currency": "5A1aii", "interest_infrastructure_fund": "5A1aiia", "interest_194LC": "5A1aiiaa", "interest_194LC_4": "5A1aiiaaP",
    "interest_194LC_9": "5A1aiiaa2P", "interest_194LD": "5A1aiiab", "interest_business_trust": "5A1aiiac", "units_foreign_currency": "5A1aiii",
    "royalty_or_technical_fees": "5A1bA", "interest_115AC": "5AC1ab", "dividend_115AC": "5AC1abD", "fpi_income": "5AD1i", "fpi_interest_194LD": "5AD1iP",
    "fpi_dividend": "5AD1iDiv", "sportsperson_or_entertainer": "5BBA", "nri_investment_income": "5Ea"}
OWN_FIELD = {"lottery": "LtryPzzlChrgblUs115BB", "online_games": "IncChrgblUs115BBJ", "unexplained": "CashCreditsUs68"}
GAIN_ROWS = {"1A": "short_term_111A", "21": "long_term_112", "2A": "long_term_112A"}
OTHER_GAIN_ROWS = ("22", "21ciii", "5AC1c", "5ACA1b", "5ADii", "5ADiiiP", "5ADiii", "5AD1biip", "5Eb", "PTI_STCG20P", "PTI_STCG30P",
                   "PTI_LTCG12_5P112A", "PTI_LTCG12_5P")
RATE_ROWS = [*GAIN_ROWS, *OTHER_GAIN_ROWS, *FLAT_RATE.values(), "1", "DTAAOS", "DTAASTCG", "DTAALTCG", "5BB", "5BBJ", "5BBE", "5BBH"]
# Loss tables: {the row's number in the Excel utility: its name here}
THIS_YEAR = {8: "Salary", 9: "HP", 14: "STCG20Per", 15: "STCG30Per", 16: "STCGAppRate", 17: "STCGDTAARate", 19: "LTCG12_5Per", 21: "LTCGDTAARate",
             22: "OthSrcExclRaceHorse", 23: "OthSrcRaceHorse"}
EARLIER = {40: "STCG20Per", 41: "STCG30Per", 42: "STCGAppRate", 43: "STCGDTAARate", 45: "LTCG12_5Per", 47: "LTCGDTAARate"}


def _financial_year(day) -> str:
    start = day.year - (day.month < 4)
    return f"{start}-{(start + 1) % 100:02d}"


def _sales(t, r) -> dict:
    equity, short, long = [0, 0, 0], [0, 0, 0], [0, 0, 0]  # sale price, cost with improvements, expenses
    shares, short_land, long_land = [], [], []
    for s, worked in zip(t.sales, r["capital_gains"]["sales"]):
        is_long, improved = worked["term"] == "long", sum(i.amount for i in s.improvements)
        if s.kind == "land_or_building":
            row = {"FullConsideration": s.sale_price, "PropertyValuation": s.stamp_value or s.sale_price, "AquisitCost": s.cost,
                   "ExpOnTrans": s.transfer_expenses, "DateofSale": str(s.sold_on), "DateofPurchase": str(s.bought_on)}
            spent = [{"ImproveDate": _financial_year(i.spent_on), "ImproveCost": i.amount} for i in s.improvements]
            (long_land if is_long else short_land).append(row | (
                {"CostOfImprovements": {"CostOfImprovementsDtls": spent}, "ExemptionOrDednUs54": {"ExemptionOrDednUs54Dtls": []}} if is_long
                else {"ImproveCost": improved, "DeductionUs54B": 0}))
        elif s.kind == "listed_equity" and is_long:
            before = str(s.bought_on) < "2018-02-01"
            shares.append({"ShareOnOrBefore": "BE" if before else "AE", "NumSharesUnits": 1, "SalePricePerShareUnit": s.sale_price, "TotSaleValue": s.sale_price,
                           "AcquisitionCost": s.cost, "FairMktValuePerShareunit": s.fair_value_2018, "ExpExclCnctTransfer": s.transfer_expenses})
        else:
            total = equity if s.kind == "listed_equity" else long if is_long else short
            for i, amount in enumerate((s.sale_price, s.cost + improved, s.transfer_expenses)):
                total[i] += amount

    def costs(total):
        return {"DeductSec48": {"AquisitCost": total[1], "ImproveCost": 0, "ExpOnTrans": total[2]}}
    return {
        SHORT + "EquityMFonSTT": [{"MFSectionCode": "1A", "EquityMFonSTTDtls": {"FullConsideration": equity[0], "LossSec94of7Or94of8": 0} | costs(equity)}],
        SHORT + "SaleOnOtherAssets": {"FullValueConsdOthUnqshr": short[0]} | costs(short), SHORT + "SaleofLandBuild.SaleofLandBuildDtls": short_land,
        LONG + "SaleofAssetNADtls.SaleofAssetNA": {"FullValueConsdOthUnqshr": long[0]} | costs(long),
        LONG + "SaleofLandBuild.SaleofLandBuildDtls": long_land, "Schedule112A.Schedule112ADtls": shares,
        "ScheduleVDA.ScheduleVDADtls": [{"DateofTransfer": "2025-06-01", "ConsidReceived": c.sale_price, "AcquisitionCost": c.cost} for c in t.crypto_sales]}


def _salary_and_houses(t) -> dict:
    def salary(i, s):
        put_off = t.startup_shares.value_taxed_this_year if i == 0 else 0
        return {"NatureOfEmployment": "OTH", "Salarys": {
            "NatureOfSalary": {"OthersIncDtls": [{"NatureDesc": "1", "OthAmount": s.gross_salary - put_off}]},
            "NatureOfPerquisites": {"OthersIncDtls": [{"NatureDesc": "16", "OthAmount": put_off}]}}}
    houses = [{"IfLetOut": "S" if h.kind == "self_occupied" else "L", "PropCoOwnedFlg": "NO", "AsseseeShareProperty": 100, "Rentdetails": {
        "AnnualLetableValue": h.annual_rent, "RentNotRealized": h.unrealised_rent, "LocalTaxes": h.municipal_taxes_paid, "ArrearsUnrealizedRentRcvd": 0,
        "Section24B": {"Section24BDtls": [{"InterestUs24B": h.loan_interest}]}}} for h in t.house_properties]
    return {"ScheduleS.Salaries": [salary(i, s) for i, s in enumerate(t.salaries)], "ScheduleHP.PropertyDetails": houses}


def _other_sources(o, resident: bool) -> dict:
    flat = {kind: sum(x.amount for x in o.flat_rate_income if x.kind == kind) for kind in (*OWN_FIELD, *FLAT_RATE)}
    flat["dividend_115A"] += 0 if resident else o.dividend
    return {OTHER + "IntrstFrmSavingBank": o.savings_interest, OTHER + "IntrstFrmTermDeposit": o.deposit_interest, OTHER + "DividendOthThan22e": o.dividend if resident else 0,
            OTHER + "FamilyPension": o.family_pension, OTHER + "OthersInc.OthersIncDtls": [{"OthAmount": o.other}],
            OTHER + "Deductions.Expenses": o.other_expenses, "ScheduleOS.IncFromOwnHorse.Receipts": o.race_horse_receipts,
            "ScheduleOS.IncFromOwnHorse.DeductSec57": o.race_horse_expenses,
            OTHER + "OthersGrossDtls": [{"SourceDescription": FLAT_RATE[k], "SourceAmount": flat[k]} for k in FLAT_RATE if flat[k]]
            } | {OTHER + field: flat[kind] for kind, field in OWN_FIELD.items()}


def _earlier_losses(t) -> dict:
    data = {}
    for y in t.losses_brought_forward:
        ago = 2026 - int(y.assessment_year[:4])
        name = "PrevYrToAY" if ago == 1 else f"Prev{ago}{ {2: 'nd', 3: 'rd'}.get(ago, 'th')}YearFromAY"
        start, on_time = f"ScheduleCFL.LossCFFrom{name}.CarryFwdLossDetail.", y.return_filed_on_time
        data |= {start + "TotalHPPTILossCF": y.house_property, start + "TotalLTCGPTILossCF": y.long_term if on_time else 0,
                 start + "TotalSTCGPTILossCF": y.short_term if on_time else 0, start + "OthSrcLossRaceHorseCF": y.race_horses if on_time else 0}
    return data


def _our_set_off(r) -> dict:
    """Our shares of each loss, typed over the utility's own order, as its editing option allows."""
    data = {name + ".EditAutopoulatedDetail": "Y" for name in ("ScheduleCGFor23", "ScheduleCYLA", "ScheduleBFLA", "ScheduleSI")}
    for against, amount in r["losses_set_off_against"].get("short_term_loss", {}).items():
        field = {"short_term_111A": "InStcg20Per.StclSetoffAppRate", "short_term_slab": "InStcgAppRate.StclSetoff20Per"}.get(against, "InLtcg12_5Per.StclSetoff20Per")
        data[GAINS + "CurrYrLosses." + field] = data.get(GAINS + "CurrYrLosses." + field, 0) + amount
    excel, sheet = cells(r), "CYLA - BFLA!"
    for row, name in THIS_YEAR.items():
        for column, field in (("G", "HPlossCurYrSetoff"), ("I", "OthSrcLossNoRaceHorseSetoff")):
            if f"{sheet}{column}{row}" in excel:
                data[f"ScheduleCYLA.{name}.IncCYLA.{field}"] = int(excel[f"{sheet}{column}{row}"])
    return data | {f"ScheduleBFLA.{name}.IncBFLA.BFlossPrevYrUndSameHeadSetoff": int(excel[f"{sheet}G{row}"]) for row, name in EARLIER.items()}


def _rate_rows(r, our_set_off: bool) -> list:
    if not our_set_off:
        return [{"SecCode": code} for code in RATE_ROWS]
    gains = {code: r["tax_at_special_rates"].get(name, {}).get("income", 0) for code, name in GAIN_ROWS.items()} | dict.fromkeys(OTHER_GAIN_ROWS, 0)
    return [{"SecCode": code} | ({"SplRateInc": gains[code]} if code in gains else {}) for code in RATE_ROWS]


def case(t, r, our_set_off: bool) -> dict:
    """`our_set_off`: use our order of loss set-off, not the one the utility fills in by itself."""
    old, o = r["regime"] == "old", t.other_sources
    royalty = r["minimum_tax"]["deductions_added_back"]  # the part of 80QQB and 80RRB that reduced the income
    in_80qqb = min(royalty, r["deductions_chapter_via"].get("80QQB", 0))
    fixed = {VIA + "Section80C": t.deductions.section_80c if old else 0, VIA + "Section80TTA": o.savings_interest if old else 0,
             VIA + "Section80TTB": o.savings_interest + o.deposit_interest if old else 0, VIA + "Section80QQB": in_80qqb,
             VIA + "Section80RRB": royalty - in_80qqb, "ScheduleESOP.ScheduleESOP2122_Type.TaxPayableCurrentAY": t.startup_shares.earlier_tax_now_due,
             "ScheduleAMTC.TaxSection115JD": r["minimum_tax_credit_used"]} | {TAX + f"TaxRelief.Section{s}": r[f"relief_{s}"] for s in (89, 90, 91)}
    data = {GEN + "PersonalInfo.DOB": str(t.date_of_birth), GEN + "PersonalInfo.Status": "H" if t.status == "huf" else "I",
            GEN + "FilingStatus.ResidentialStatus": STATUS[t.residence], GEN + "FilingStatus.OptOutNewTaxRegime": "Y" if old else "N",
            GEN + "FilingStatus.ReturnFileSec": 11, GEN + "FilingStatus.BenefitUs115HFlg": "N", "ScheduleEI.GrossAgriRecpt": t.agricultural_income,
            "Schedule80GGC.Schedule80GGCDetails": [{"DonationAmtOtherMode": t.deductions.section_80ggc}],
            "ScheduleSI.SplCodeRateTax": _rate_rows(r, our_set_off)}
    data |= fixed | _salary_and_houses(t) | _other_sources(o, t.is_resident) | _sales(t, r) | _earlier_losses(t) | (_our_set_off(r) if our_set_off else {})
    return {"form": "itr2", "filed": str(t.filing_date), "data": data, "fixed": list(fixed), "want": list(LINES.values())}


def ours(r) -> dict:
    return {line: r[line] for line in LINES if isinstance(r.get(line), int)} | {
        "income_from_salary": r["salary"]["income_from_salary"], "income_from_other_sources": r["other_sources"]["income_from_other_sources"],
        "tax_on_old_land_ignored": r["capital_gains"]["tax_on_old_land_ignored"], "total_deductions": r["deductions_chapter_via"]["total_allowed"],
        "tax_at_special_rates": sum(x["tax"] for x in r["tax_at_special_rates"].values()), "minimum_tax": r["minimum_tax"]["tax"],
        "house_loss_left": r["losses_carried_forward"]["house_property"]}


def differences(r, u: dict) -> dict:
    """{line: (ours, the utility's)} where they are more than Rs 6 apart: the utility rounds some steps that we do not."""
    mine, field = ours(r), LINES["startup_share_tax_put_off"]
    u = u | {field: min(u[field], r["tax_with_cess"] if not mine["minimum_tax"] else u[field])}  # it can put off more than the year's tax
    return {line: (mine[line], u[field]) for line, field in LINES.items() if abs(mine[line] - u[field]) > 6}


def known(t, r) -> tuple:
    """The lines the utility is known to work out differently for this person: docs/itr2_scenarios.md lists the groups."""
    total, special = r["total_income"], r["tax_at_special_rates"]
    slab_income = total - sum(x["income"] for x in special.values())
    new, farm, dividend = r["regime"] == "new", t.agricultural_income > 5000, r["dividend_with_limited_surcharge"]
    if new and farm and 1200000 < slab_income < 1400000:
        return ("rebate_87A", "tax_after_rebate", *AFTER_SURCHARGE)
    if total > 20000000 and (farm and dividend or new and any("dividend" in name for name in special)):
        return AFTER_SURCHARGE
    floor = max((f for f in (5000000, 10000000, 20000000, 50000000) if total > f), default=None)
    exempt_by_age = t.date_of_birth <= date(1946 if t.is_resident and t.status != "huf" else 1966, 4, 1)
    if floor and total < floor * (1.2 if farm else 1.13) and (  # marginal relief
            "unexplained" in special or exempt_by_age or dividend or special and (slab_income < 2400000 or farm or new and floor == 50000000)):
        return AFTER_SURCHARGE
    return ("startup_share_tax_put_off", "net_tax") if "unexplained" in special and t.startup_shares.value_taxed_this_year else ()
