"""The return file: it must fit the department's format, its sums must hold, and it must refuse rather than guess. All people are invented."""
import copy
import json
import random

import pytest

from app.engine import compute
from app.filing.checks import wrong_sums
from app.filing.make import make
from app.filing.sums import at
from prosperr.itr2.models import Itr2Taxpayer
from tests.invented import itr1_taxpayer
from tests.invented_business import itr4_taxpayer
from tests.invented_gains import with_everything, with_gains, with_minimum_tax

from .filing import answered, supported

PEOPLE = 25
KINDS = {"ITR-1": ("ITR-1", itr1_taxpayer, dict), "salary in ITR-2": ("ITR-2", itr1_taxpayer, lambda x: {k: v for k, v in x.items() if k in Itr2Taxpayer.model_fields}), "gains": ("ITR-2", with_gains, supported), "everything": ("ITR-2", with_everything, supported),
         "presumptive": ("ITR-4", itr4_taxpayer, dict)}
EXPECTED = ("The old regime cannot be chosen", "A house property loss above", "House property loss of", "A profit u/s 44ADA above")  # the only reasons to refuse these people


def person(kind: str, rng: random.Random) -> tuple[str, dict]:
    """Someone who may use the form: above Rs 50 lakh, ITR-4 has no result to file."""
    form, invent, cut = KINDS[kind]
    while True:
        inputs = cut(invent(rng).model_dump(mode="json", exclude_unset=True))
        if form != "ITR-4" or not any("Rs 50 lakh" in x for regime in ("new", "old") for x in compute(form, inputs)[f"{regime}_regime"].get("issues", [])):
            return form, inputs


@pytest.mark.parametrize("regime", ["new", "old"])
@pytest.mark.parametrize("kind", KINDS)
def test_files_fit_the_format_and_add_up(kind, regime):
    rng, ready = random.Random(f"{kind} {regime}"), 0
    for _ in range(PEOPLE):
        made, _ = answered(*person(kind, rng), regime)
        ready += made.ready
        assert not made.faults and not made.case, (made.faults, made.case)
        assert made.ready or all(x.startswith(EXPECTED) for x in made.cannot), made.cannot
    assert ready >= PEOPLE * (0.9 if regime == "new" else 0.4)  # late filers cannot have the old regime


@pytest.mark.parametrize("invent, reason", [(with_minimum_tax, "Minimum tax"), (with_everything, "")])
def test_what_is_not_covered_is_refused(invent, reason):
    rng = random.Random("refused")
    for _ in range(10):
        made, _ = answered("ITR-2", invent(rng).model_dump(mode="json", exclude_unset=True), "new")
        assert not made.ready and made.cannot and any(reason in x for x in made.cannot)


SIMPLE = {"date_of_birth": "1985-05-05", "filing_date": "2026-07-10", "salaries": [{"gross_salary": 2000000, "basic_plus_da": 1000000}], "tds_tcs": 100000}


def test_nothing_is_made_up():
    made = make("ITR-2", SIMPLE, "new", None, {}, True)
    asked = {q["key"] for q in made.missing}
    assert not made.ready and {"told.director_in_company", "told.held_unlisted_shares", "told.has_foreign_assets"} <= asked
    assert any(q["label"] == "PAN" or "PAN" in q["label"] for q in made.missing)


def test_foreign_assets_and_a_draft_are_refused():
    _, typed = answered("ITR-2", SIMPLE, "new")
    assert make("ITR-2", SIMPLE, "new", None, typed, True).ready
    assert "Foreign assets (Schedule FA)" in make("ITR-2", SIMPLE, "new", None, typed | {"told.has_foreign_assets": "Y"}, True).cannot
    assert not make("ITR-2", SIMPLE, "new", None, typed, False).ready
    assert not make("ITR-2", SIMPLE | {"income_year": "2026-27"}, "new", None, typed, True).ready


def test_the_file_does_not_say_who_made_it():
    made, _ = answered("ITR-1", SIMPLE, "new")
    assert made.ready and not {"SWCreatedBy", "JSONCreatedBy"} & set(made.file["ITR"]["ITR1"]["CreationInfo"])


def test_what_was_typed_comes_back_and_mistakes_are_named():
    _, typed = answered("ITR-1", SIMPLE, "new")
    made = make("ITR-1", SIMPLE, "new", None, typed, True)
    assert {q["key"] for q in made.given} <= set(typed) and len(made.given) > 10
    key = next(q["key"] for q in made.given if "IFSC" in q["label"])
    wrong = [q for q in make("ITR-1", SIMPLE, "new", None, typed | {key: "nonsense"}, True).missing if q["key"] == key]
    assert wrong and wrong[0]["problem"] and wrong[0]["typed"] == "nonsense"


@pytest.mark.parametrize("path", ["PartB-TI.TotalIncome", "PartB-TI.TotalTI", "ScheduleS.TotalGrossSalary", "PartB_TTI.ComputationOfTaxLiability.EducationCess", "PartB_TTI.TaxPaid.TaxesPaid.TDS", "ScheduleCYLA.Salary.IncCYLA.IncOfCurYrAfterSetOff"])
def test_the_checks_see_a_wrong_sum(path):
    made, _ = answered("ITR-2", SIMPLE, "new")
    f = copy.deepcopy(made.file["ITR"]["ITR2"])
    tax = f["PartB_TTI"]
    result = {"total_income": at(f, "PartB-TI.TotalIncome"), "net_tax": at(tax, "ComputationOfTaxLiability.NetTaxLiability"), "total_liability": at(tax, "ComputationOfTaxLiability.AggregateTaxInterestLiability"),
              "refund": at(tax, "Refund.RefundDue"), "tax_payable": at(tax, "TaxPaid.BalTaxPayable")}
    assert wrong_sums("ITR-2", f, result) == []
    *steps, last = path.split(".")
    box = f
    for step in steps:
        box = box[step]
    box[last] += 100
    assert wrong_sums("ITR-2", f, result)


def test_the_figures_of_the_case_stay_as_they_are():
    before = json.dumps(SIMPLE)
    answered("ITR-2", SIMPLE, "new")
    assert json.dumps(SIMPLE) == before
