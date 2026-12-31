"""The computation sheet: its columns must add up, and it must print for every kind of case."""
import random
from io import BytesIO

import pdfplumber
import pytest

from app.engine import compute
from app.output.sheet import indian, rows_of, sheet
from app.output.business import profit_rows
from app.results.explain import explain
from app.results.lines import lines
from prosperr.itr3.models import Itr3Taxpayer
from tests.invented import itr1_taxpayer
from tests.invented_business import itr3_taxpayer, itr4_taxpayer, with_units
from tests.invented_gains import with_everything, with_gains, with_minimum_tax

PARTS = ("Income", "Tax")


def state_of(form: str, inputs: dict) -> dict:
    result = compute(form, inputs)
    regimes = [g for g in ("new", "old") if "refund" in (result.get(f"{g}_regime") or {})]
    return {"result": result, "inputs": inputs, "form": {"form": form}, "lines": {g: lines(result[f"{g}_regime"]) for g in regimes},
            "workings": {g: explain(form, inputs, result[f"{g}_regime"]) for g in regimes}}


def check_sums(state: dict, regime: str) -> None:
    """From the top to each total, what stands in the amount column adds up to it. Rounding by law is up to Rs 5; tax lines are each shown in whole rupees."""
    for part in PARTS:
        running = steps = 0
        for kind, words, amount in rows_of(state["workings"][regime], part, state["result"][f"{regime}_regime"]):
            if kind == "step":
                steps += amount
            elif kind == "total":
                assert abs(running - amount) <= 5, (part, words, running, amount)
                running = amount
            elif amount is not None:
                assert kind != "sum" or abs(steps - amount) <= 3, (part, words, steps, amount)
                running, steps = running + amount, 0


def shared_business(rng):
    """Business income under the Portuguese Civil Code, with income of others that is taxed here."""
    t = itr3_taxpayer(rng).model_dump(exclude_unset=True)
    t["spouse_income_5a"] = dict(business=rng.randrange(-300000, 900000), speculation=rng.randrange(-50000, 50000))
    t["income_of_others"] = [dict(whose="spouse", business=rng.randrange(-200000, 300000))]
    return Itr3Taxpayer(**t)


@pytest.mark.parametrize("form, make", [("ITR-1", itr1_taxpayer), ("ITR-2", with_gains), ("ITR-2", with_minimum_tax), ("ITR-2", with_everything),
                                       ("ITR-3", itr3_taxpayer), ("ITR-3", with_units), ("ITR-3", shared_business), ("ITR-4", itr4_taxpayer)])
def test_columns_add_up(form, make):
    rng, seen = random.Random("sheet"), 0
    for _ in range(300):
        state = state_of(form, make(rng).model_dump(mode="json", exclude_unset=True))
        for regime in state["workings"]:
            if state["workings"][regime]:
                check_sums(state, regime)
                seen += 1
    assert seen > 300  # both regimes of most people


def test_it_prints_the_figures_and_who_it_is_for():
    inputs = dict(date_of_birth="1990-06-15", filing_date="2026-07-20", salaries=[dict(gross_salary=1840000)], house_properties=[dict(kind="self_occupied", loan_interest=200000)],
                  other_sources=dict(savings_interest=14000, dividend=18000), tds_tcs=120000,
                  sales=[dict(kind="listed_equity", bought_on="2023-06-01", sold_on="2025-11-10", sale_price=400000, cost=150000)])
    state = state_of("ITR-2", inputs)
    for regime in ("new", "old"):
        with pdfplumber.open(BytesIO(sheet(state, regime, "Assessment year 2026-27", "Test <Person>", "ABCPE1234F"))) as pdf:
            text = "\n".join(p.extract_text() for p in pdf.pages)
        own = state["lines"][regime]
        assert "Test <Person>" in text and "ABCPE1234F" in text and "DRAFT" in text and "10 Nov 2025" in text
        assert all(indian(own[k]) in text for k in ("total_income", "net_tax", "total_liability"))


def test_the_profit_of_each_business_adds_up():
    rng, seen = random.Random("profits"), 0
    for _ in range(150):
        result = compute("ITR-3", itr3_taxpayer(rng).model_dump(mode="json", exclude_unset=True))
        for regime in ("new_regime", "old_regime"):
            for b in result.get(regime, {}).get("business", {}).get("businesses", []):
                assert sum(amount for _, amount in profit_rows(b)) == b["profit"]
                seen += not any("Part of the loss" in words for words, _ in profit_rows(b))
    assert seen > 200


def test_it_prints_a_business():
    inputs = dict(date_of_birth="1980-01-01", filing_date="2026-08-20", tds_tcs=50000,
                  businesses=[dict(name="Design <studio>", kind="business", turnover=5000000, net_profit=1400000, depreciation_in_books=60000, not_allowed=dict(personal=25000),
                                   asset_blocks=[dict(kind="plant", rate_percent=40, opening_value=100000)]), dict(name="F&O", kind="business", turnover=300000, net_profit=-90000)])
    state = state_of("ITR-3", inputs)
    with pdfplumber.open(BytesIO(sheet(state, "new", "Assessment year 2026-27"))) as pdf:
        text = "\n".join(p.extract_text() for p in pdf.pages)
    assert "Design <studio>" in text and "Not allowed: personal" in text and "14,45,000" in text and "(90,000)" in text  # 14,00,000 + 60,000 + 25,000 - 40,000
    assert state["lines"]["new"]["income_from_business"] == 1355000


@pytest.mark.parametrize("n, text", [(0, "0"), (999, "999"), (1234567, "12,34,567"), (-200000, "(2,00,000)")])
def test_amounts(n, text):
    assert indian(n) == text
