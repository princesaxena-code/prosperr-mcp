"""What only ITR-3 has in its return file. The figures are worked out by hand; all people are invented."""
import copy
import json
import random

import pytest

from app.engine import compute
from app.filing.checks import wrong_sums
from app.filing.make import Made, make
from app.filing.profit_schedule import NOT_ALLOWED, SECTION_28, SECTION_41
from app.filing.sums import at
from tests.invented_business import itr3_taxpayer
from tests.official_utility.offline import run

from .filing import answered, supported

SHEET = {"sheet.FundSrc.PropFund.PropCap": "100000", "sheet.FundApply.CurrAssetLoanAdv.CurrAsset.CashOrBankBal.BankBal": "100000"}
BASE = {"date_of_birth": "1985-05-05", "filing_date": "2026-07-20"}
TRADER = {"name": "Shop", "kind": "business", "turnover": 5000000, "net_profit": 800000, "cash_over_5_percent": False}
REFUSED = ("A gain or loss on assets", "Depreciation of the year that is more", "Losses of earlier years set off in an order", "ITR-3 is for income from", "Income from race horses", "The old regime cannot be chosen", "A house property loss above", "House property loss of", "Losses on sales set off")
# Fields the utility fills by itself, rows whose order is free, and s.234B and 234C, where the known differences are in rule_checker/results/2025-26/FINDINGS.md.
OWN = ("Verification.", "PartB_TTI.Refund.BankAccountDtls", "PartA_GEN1.PersonalInfo.AlternateAddress", "ScheduleSI.SplCodeRateTax", "PartB_TI.IncChargeableTaxSplRates", "ScheduleOS.IncFrmOnGames", "Schedule112A.Schedule112ADtls",
       "ScheduleVIA.DeductUndChapVIA.Section80", "ScheduleCYLA.", "ScheduleBFLA.", "PartB_TTI.ComputationOfTaxLiability.IntrstPay.IntrstPayUs234", "PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.SurchargeOnAboveCroreBeforeMarginal")


def itr3(inputs: dict, regime: str = "new", typed: dict | None = None) -> dict:
    made = tried(inputs, regime, typed)
    assert made.ready, (made.cannot, made.case, made.faults, [q["label"] for q in made.missing if not q["optional"]])
    return made.file["ITR"]["ITR3"]


def tried(inputs: dict, regime: str = "new", typed: dict | None = None) -> Made:
    return answered("ITR-3", inputs, regime, typed=SHEET | (typed or {}))[0]


def differences(files: list[dict], filed: str) -> list[tuple]:
    """Fields of finished files that the department's own formulas work out differently, by more than Rs 2 of rounding."""
    cases = [{"form": "itr3", "filed": filed, "file": {**f, "PartB_TI": f["PartB-TI"]}} for f in files]  # the utility's own name for that part
    return [(path, have, want) for found in run(cases) for path, have, want in found
            if have is not None and not path.startswith(OWN) and (isinstance(want, str) or abs(have - want) > (10 if path.endswith("TotalIncome") else 2))]


def person(rng: random.Random) -> dict:
    d = supported(json.loads(itr3_taxpayer(rng).model_dump_json(exclude_unset=True)))
    d.pop("specified_losses_brought_forward", None)
    d["businesses"] = [{**b, "asset_blocks": [{**x, "nothing_left": False} for x in b.get("asset_blocks", [])]} for b in d.get("businesses", []) if b["kind"] != "specified"]
    for b in d["businesses"]:
        b["turnover"] = max(b["turnover"], b["net_profit"])
    return d


@pytest.mark.parametrize("part", range(4))
@pytest.mark.parametrize("regime", ["new", "old"])
def test_files_fit_the_format_and_the_departments_formulas(regime, part):
    rng, files = random.Random(f"{regime} {part}"), []
    for _ in range(12):
        made = tried(person(rng), regime)
        assert not made.faults and all("no result" in x for x in made.case), (made.faults, made.case)
        assert made.ready or made.case or all(x.startswith(REFUSED) for x in made.cannot), made.cannot
        files += [made.file["ITR"]["ITR3"]] if made.ready else []
    assert len(files) >= 3 and differences(files, "2026-07-20") == []


@pytest.mark.parametrize("regime", ["new", "old"])
def test_every_adjustment_reaches_the_right_line(regime):
    """Random amounts not allowed, added, allowed late and still unpaid, on a shop with an interest income of its own."""
    rng, files = random.Random(regime), []
    for _ in range(10):
        def some(names) -> dict:
            return {x: rng.randrange(1, 60000) for x in rng.sample(sorted(names), 3)}
        shop = TRADER | {"not_allowed": some(set(NOT_ALLOWED) - {"employees_fund_share_late", "to_exempt_income"}), "added_income": some({*SECTION_41, *SECTION_28, "other"}), "also_allowed": some({"earlier_dues_now_paid", "earlier_tds_now_paid", "other"}),
                         "unpaid_dues": [{"kind": x, "amount": 1000 + i, "paid_on": None} for i, x in enumerate(("tax_or_duty", "loan_interest", "leave_pay"))], "taxed_elsewhere": {"dividend_and_interest": 5000, "expenses_for_them": 700}}
        files.append(itr3(BASE | {"date_of_birth": "1985-05-05", "businesses": [shop], "other_sources": {"deposit_interest": 5000}} | ({"regime_option": {"filed_on": "2026-07-01"}} if regime == "old" else {}), regime))
    assert differences(files, "2026-07-20") == []


@pytest.mark.parametrize("profit, eligible", [(800000, 38251), (20000, 20000)])
def test_a_political_donation_counts_only_up_to_the_income(profit, eligible):
    file = itr3(BASE | {"date_of_birth": "1985-05-05", "businesses": [TRADER | {"net_profit": profit}], "deductions": {"section_80ggc": 38251}, "regime_option": {"filed_on": "2026-07-01"}}, "old")
    assert at(file, "Schedule80GGC.TotalDonationsUs80GGC") == 38251 and at(file, "Schedule80GGC.TotalEligibleDonationAmt80GGC") == eligible
    assert differences([file], "2026-07-20") == []


def test_a_shop_with_books():
    """Sales 50 lakh + stock 4 lakh - opening 3 lakh - purchases 38 lakh = gross profit 13 lakh. Less wages 3 lakh, depreciation 1 lakh and other costs of 1 lakh: 8 lakh.
    By the Act: + 1 lakh in the books - 15% of 4 lakh; + 20,000 spent on himself."""
    shop = TRADER | {"depreciation_in_books": 100000, "asset_blocks": [{"kind": "plant", "rate_percent": 15, "opening_value": 400000}], "not_allowed": {"personal": 20000}}
    lines = {"ClsngStckOfFinishedStcks": "400000", "OpngStckOfFinishedStcks": "300000", "Purchases": "3800000", "EmployeeComp.SalsWages": "300000", "SaleOfServices": "0"}
    f = itr3(BASE | {"businesses": [shop]}, typed={f"books.0.{k}": v for k, v in lines.items()})
    p, bp = f["PARTA_PL"], f["ITR3ScheduleBP"]["BusinessIncOthThanSpec"]
    assert f["TradingAccount"]["GrossProfitFrmBusProf"] == 1300000 and p["DebitsToPL"]["OtherExpenses"] == 100000
    assert (p["DebitsToPL"]["PBIDTA"], p["DebitsToPL"]["PBT"]) == (900000, 800000)
    assert (bp["DepreciationDebPLCosAct"], bp["DepreciationAllowITAct32"]["TotDeprAllowITAct"], bp["AmtDebPLDisallowUs37"], bp["NetPLBusOthThanSpec7A7B7C"]) == (100000, 60000, 20000, 860000)
    assert f["ScheduleDPM"]["PlantMachinery"]["Rate15"]["DepreciationDetail"]["WDVLastDay"] == 340000 and f["PartB-TI"]["TotalIncome"] == 860000
    assert f["PartA_GEN1"]["FilingStatus"]["ItrFilingDueDate"] == "2026-08-31" and differences([f], "2026-07-20") == []


def test_futures_and_intraday():
    """Futures: a loss of 2 lakh after costs of 10,000. Intraday: a profit of 50,000. The loss takes the 50,000 inside the head, and 1.5 lakh of the interest."""
    books = [{"name": "Futures", "kind": "business", "turnover": 3000000, "net_profit": -200000, "cash_over_5_percent": False}, {"name": "Intraday", "kind": "speculation", "turnover": 90000, "net_profit": 50000, "cash_over_5_percent": False}]
    f = itr3(BASE | {"businesses": books, "other_sources": {"deposit_interest": 900000}}, typed={"books.0.futures": "Y", "books.0.spent": "10000"})
    assert (f["TradingAccount"]["TurnoverFutureTrd"], f["TradingAccount"]["IncomeFutureTrd"], f["PARTA_PL"]["DebitsToPL"]["OtherExpenses"]) == (3000000, -190000, 10000)
    e = f["ITR3ScheduleBP"]["BusSetoffCurrYr"]
    assert (e["LossSetOffOnBusLoss"], e["TotLossSetOffOnBus"], e["LossRemainSetOffOnBus"]) == (200000, 50000, 150000)
    assert at(f, "ScheduleCYLA.OthSrcExclRaceHorse.IncCYLA.BusLossSetoff") == 150000 and f["PartB-TI"]["TotalIncome"] == 750000 and differences([f], "2026-07-20") == []


def test_a_partner():
    """Interest and pay from the firm are business income; the share of profit is exempt. The firm is audited, so there is until the audit date."""
    f = itr3(BASE | {"firms": [{"name": "ABC and Co", "interest": 120000, "pay": 600000, "share_of_profit": 300000, "firm_is_audited": True}]})
    row = f["ScheduleIF"]["PartnerFirmDetails"][0]
    assert (row["IntrstAmtDueOrRecv"], row["RemunernAmtDueOrRecv"], row["ProfitShareAmt"], row["IsLiableToAudit"]) == (120000, 600000, 300000, "Y")
    assert f["PartB-TI"]["TotalIncome"] == 720000 and f["PartA_GEN1"]["FilingStatus"]["ItrFilingDueDate"] == "2026-10-31"
    assert f["PartA_GEN2"]["NatOfBus"]["NatureOfBusiness"][0]["Code"] == "00001" and differences([f], "2026-07-20") == []


def test_without_books():
    small = TRADER | {"turnover": 900000, "net_profit": 300000}
    f = itr3(BASE | {"businesses": [small]}, typed={"books.0.kept": "N", "books.0.bank": "700000", "books.0.gross": "450000", "sheet.TotSundryDbtAmt": "5000"})
    x = f["PARTA_PL"]["NoBooksOfAccPL"]
    assert (x["GrsRcptOtherMode"], x["Expenses"], x["NetProfit"], x["TotBusinessProfession"]) == (200000, 150000, 300000, 300000)
    assert f["PARTA_BS"]["NoBooksOfAccBS"]["TotSundryDbtAmt"] == 5000 and differences([f], "2026-07-20") == []


def test_dues_and_dividends_in_the_accounts():
    """Bonus of 40,000 never paid comes back. Dividends of 30,000 in the accounts are taxed under other sources."""
    shop = TRADER | {"unpaid_dues": [{"kind": "bonus", "amount": 40000, "paid_on": None}], "taxed_elsewhere": {"dividend_and_interest": 30000}}
    f = itr3(BASE | {"businesses": [shop], "other_sources": {"dividend": 30000}}, typed={"books.0.Dividends": "30000"})
    bp = f["ITR3ScheduleBP"]["BusinessIncOthThanSpec"]
    assert bp["IncRecCredPLOthHeadDtls"]["Dividend"] == 30000 and bp["AmtDebPLDisallowUs43B"] == 40000 == f["PARTA_OI"]["AmtDisall43B"]["AmtUs43B"]["EmpBonusComm"]
    assert bp["NetPLBusOthThanSpec7A7B7C"] == 810000 and f["PartB-TI"]["TotalIncome"] == 840000 and differences([f], "2026-07-20") == []
    assert any("belongs to other sources" in x for x in tried(BASE | {"businesses": [shop]}).case)


def test_beside_a_presumed_profit():
    more = {"presumptive": {"professions": [{"name": "Consulting", "receipts": 3000000, "received_in_cash": 100000}], "goods_carriages": [{"registration": "DL01AB1234", "gross_weight_kg": 7500, "months_owned": 12}]}}
    f = itr3(BASE | {"businesses": [TRADER]} | more)
    bp = f["ITR3ScheduleBP"]["BusinessIncOthThanSpec"]
    assert (bp["PLUs44sChapXIIG"], bp["DeemedProfitBusUs"]["TotDeemedProfitBusUs"], bp["NetPLBusOthThanSpec7A7B7C"]) == (1590000, 1590000, 2390000) and differences([f], "2026-07-20") == []


def test_an_audit():
    f = itr3(BASE | {"businesses": [TRADER | {"turnover": 150000000, "net_profit": 9000000}]})
    a = f["PartA_GEN2"]["AuditInfo"]
    assert (a["LiableSec44ABflg"], a["TotalSalesExcOneCr"], a["Cndnfor44AB"], a["AuditReportFurnishDate"]) == ("Y", "MoreThan10CR", "bi", "2026-06-30") and f["PartA_GEN1"]["FilingStatus"]["ItrFilingDueDate"] == "2026-10-31"
    assert differences([f], "2026-07-20") == []


def test_losses_of_earlier_years():
    """The 3 lakh of business loss and 1 lakh of unused depreciation come off a profit of 8 lakh."""
    earlier = {"losses_brought_forward": [{"assessment_year": "2023-24", "business": 300000, "return_filed_on_time": True}], "depreciation_brought_forward": [{"assessment_year": "2023-24", "amount": 100000}]}
    f = itr3(BASE | {"businesses": [TRADER]} | earlier)
    assert at(f, "ScheduleCFL.LossCFCurrentAssmntYear2024.CarryFwdLossDetail.BusLossOthThanSpecLossCF") == 300000 and f["ITR3ScheduleUD"]["TotCurYrdepritSetoffInc"] == 100000
    assert f["PartB-TI"]["TotalIncome"] == 400000 and differences([f], "2026-07-20") == []


def test_the_old_regime_needs_form_10iea():
    f = itr3(BASE | {"businesses": [TRADER], "deductions": {"section_80c": 100000}, "regime_option": {"filed_on": "2026-07-01"}}, "old")
    assert f["PartA_GEN1"]["FilingStatus"]["F10IEACurrAYOldRegime"] == "Y" and f["PartB-TI"]["TotalIncome"] == 700000 and differences([f], "2026-07-20") == []


@pytest.mark.parametrize("more, words", [
    ({"businesses": [TRADER | {"kind": "specified"}]}, "Specified businesses"), ({"businesses": [TRADER | {"asset_blocks": [{"kind": "plant", "rate_percent": 15, "opening_value": 1000, "sold": [{"amount": 5000}]}]}]}, "s.50"),
    ({"businesses": [TRADER | {"net_profit": 10000, "asset_blocks": [{"kind": "plant", "rate_percent": 15, "opening_value": 1000000}]}]}, "Depreciation of the year")])
def test_what_is_not_covered_is_refused(more, words):
    made = tried(BASE | more)
    assert not made.ready and any(words in x for x in made.cannot)


@pytest.mark.parametrize("path", ["PARTA_PL.DebitsToPL.PBT", "ITR3ScheduleBP.BusinessIncOthThanSpec.TotAfterAddToPLDeprOthSpecInc", "ITR3ScheduleBP.IncChrgUnHdProftGain", "ScheduleDEP.SummaryFromDeprSch.TotalDepreciation", "PARTA_BS.FundSrc.TotFundSrc",
                                  "ScheduleCYLA.BusProfExclSpecProf.IncCYLA.IncOfCurYrUnderThatHead", "PartB-TI.ProfBusGain.TotProfBusGain", "PartB-TI.GrossTotalIncome"])
def test_the_checks_see_a_wrong_sum(path):
    inputs = BASE | {"businesses": [TRADER | {"asset_blocks": [{"kind": "plant", "rate_percent": 15, "opening_value": 400000}]}]}
    f = copy.deepcopy(itr3(inputs))
    result = compute("ITR-3", inputs)["new_regime"]
    assert wrong_sums("ITR-3", f, result) == []
    box = f
    *steps, last = path.split(".")
    for step in steps:
        box = box[step]
    box[last] += 100
    assert wrong_sums("ITR-3", f, result)


def test_nothing_is_made_up():
    made = make("ITR-3", BASE | {"businesses": [TRADER]}, "new", None, {}, True)
    asked = {q["key"] for q in made.missing if not q["optional"]}
    assert not made.ready and {"books.0.code", "books.0.futures", "books.method", "audit.books"} <= asked
    assert not any("no line of the accounts" in q["label"] for q in made.missing)  # not before it is known whether books are kept
