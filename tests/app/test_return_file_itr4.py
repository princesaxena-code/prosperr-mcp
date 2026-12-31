"""What only ITR-4 has in its return file. The figures are worked out by hand; all people are invented."""
import copy

import pytest

from app.filing.checks import wrong_sums
from app.filing.make import make

from .filing import answered

SHOP = {"date_of_birth": "1985-05-05", "filing_date": "2026-08-10", "presumptive": {"businesses": [{"name": "Shop", "turnover": 7000000, "received_in_cash": 1000000, "received_through_bank": 5000000, "declared_profit": 500000}]}}
CONSULTANT = {"date_of_birth": "1985-05-05", "filing_date": "2026-08-10", "presumptive": {"professions": [{"name": "Consulting", "receipts": 3000000, "received_in_cash": 100000}]}}


def itr4(inputs: dict, regime: str = "new", typed: dict | None = None) -> dict:
    made, _ = answered("ITR-4", inputs, regime, typed=typed)
    assert made.ready, (made.cannot, made.case, made.faults, [q["label"] for q in made.missing if not q["optional"]])
    return made.file["ITR"]["ITR4"]


def test_a_shop():
    """6% of 50 lakh is 3 lakh; 8% of the other 20 lakh is 1.6 lakh; the 40,000 declared above that goes to the second line."""
    f = itr4(SHOP)
    ad = f["ScheduleBP"]["PersumptiveInc44AD"]
    assert ad == {"GrsTotalTrnOver": 7000000, "GrsTrnOverBank": 5000000, "GrsTotalTrnOverInCash": 1000000, "GrsTrnOverAnyOthMode": 1000000, "PersumptiveInc44AD6Per": 300000, "PersumptiveInc44AD8Per": 200000, "TotPersumptiveInc44AD": 500000}
    assert f["IncomeDeductions"]["IncomeFromBusinessProf"] == 500000 == f["IncomeDeductions"]["TotalIncome"]
    assert f["FilingStatus"]["ItrFilingDueDate"] == "2026-08-31" and f["FilingStatus"]["ReturnFileSec"] == 11  # 10 August is on time with business income


def test_a_turnover_above_60_lakh_makes_the_return_compulsory():
    made, typed = answered("ITR-4", SHOP | {"presumptive": {"businesses": [{"name": "Shop", "turnover": 6100000, "received_in_cash": 0, "received_through_bank": 6100000}]}}, "new")
    assert made.ready and typed["person.must_file"] == "N"  # 3,66,000 is below 4 lakh
    status = made.file["ITR"]["ITR4"]["FilingStatus"]
    assert status["SeventhProvisio139"] == "Y" and status["clauseiv7provisio139iDtls"] == [{"clauseiv7provisio139iNature": "1", "clauseiv7provisio139iAmount": 6100000}]


def test_form_10iea():
    new = itr4(CONSULTANT)["FilingStatus"]
    assert new["Form10IEAEarlierAYOldRegime"] == "N" == new["F10IEACurrAYOldRegime"] and "OptOutNewTaxRegime" not in new
    old = itr4(CONSULTANT | {"regime_option": {"filed_on": "2026-08-01"}}, "old")["FilingStatus"]
    assert (old["F10IEACurrAYOldRegime"], old["F10IEADateCurrAYOldTax"], old["F10IEAAckNoCurrAYOldTax"]) == ("Y", "2026-08-01", 123456789012345)
    back = itr4(CONSULTANT | {"regime_option": {"old_regime_chosen_earlier": True, "withdrawn_earlier": True}})["FilingStatus"]
    assert (back["Form10IEAEarlierAYOldRegime"], back["F10IEAEarlierAYNewRegime"], back["AssYrF10IEANewTaxReg"]) == ("Y", "Y", "2025-26")


def test_money_received_by_a_professional():
    typed = {"bp.fees_bank": "2800000"}
    ada = itr4(CONSULTANT, typed=typed)["ScheduleBP"]["PersumptiveInc44ADA"]
    assert ada == {"GrsReceipt": 3000000, "GrsTrnOverBank44ADA": 2800000, "GrsTotalTrnOverInCash44ADA": 100000, "GrsTrnOverAnyOthMode44ADA": 100000, "TotPersumptiveInc44ADA": 1500000}
    assert any("more than the total" in x for x in make("ITR-4", CONSULTANT, "new", None, {"bp.fees_bank": "2950000"}, True).case)


def test_goods_vehicles():
    """7,500 a month for the small one; 1,000 a tonne a month for the 16-tonne one."""
    trucks = [{"registration": "DL01AB1234", "gross_weight_kg": 7500, "months_owned": 12}, {"registration": "DL01AB9999", "gross_weight_kg": 16000, "months_owned": 5}]
    f = itr4(SHOP | {"presumptive": {"goods_carriages": trucks}})
    assert [x["PresumptiveIncome"] for x in f["ScheduleBP"]["GoodsDtlsUs44AE"]] == [90000, 80000] and f["ScheduleBP"]["PersumptiveInc44AE"]["IncChargeableUnderBus"] == 170000
    odd = SHOP | {"presumptive": {"goods_carriages": [trucks[1] | {"gross_weight_kg": 16200}]}}
    assert any("whole tonnes" in x for x in make("ITR-4", odd, "new", None, {}, True).case)


def test_a_family_or_a_firm_is_refused():
    for status in ("huf", "firm"):
        made = make("ITR-4", SHOP | {"status": status}, "new" if status == "huf" else "old", None, {}, True)
        assert not made.ready and "Hindu undivided families and firms" in made.cannot


@pytest.mark.parametrize("path", ["ScheduleBP.PersumptiveInc44AD.PersumptiveInc44AD6Per", "ScheduleBP.PersumptiveInc44AE.IncChargeableUnderBus", "ScheduleBP.FinanclPartclrOfBusiness.TotalAssets", "IncomeDeductions.IncomeFromBusinessProf", "IncomeDeductions.GrossTotIncome", "TaxComputation.TotTaxPlusIntrstPay"])
def test_the_checks_see_a_wrong_sum(path):
    f = itr4(SHOP)
    t, paid = f["TaxComputation"], f["TaxPaid"]
    result = {"total_liability": t["TotTaxPlusIntrstPay"], "refund": f["Refund"]["RefundDue"], "tax_payable": paid["BalTaxPayable"]}
    assert wrong_sums("ITR-4", f, result) == []
    box = f = copy.deepcopy(f)
    *steps, last = path.split(".")
    for step in steps:
        box = box[step]
    box[last] += 100
    assert wrong_sums("ITR-4", f, result)
