"""An ITR-2 case through the API, and a check that no question of the engine is a dead end on the screen."""
import random

import pytest

from app.api.work import _with_fields
from app.intake.build import build, put
from prosperr.engine import compute_itr1, compute_itr2
from tests.invented import itr1_taxpayer
from tests.invented_gains import with_gains

from .test_flow import ANSWERS, answer, client, finish, new_case  # noqa: F401


def test_itr2_with_a_sale(client):  # noqa: F811
    case = new_case(client, "Seller")
    answer(client, case, date_of_birth="1990-06-15", **{**ANSWERS, "sold": "other"})
    sale = {"kind": "listed_equity", "sold_on": "2025-11-10", "bought_on": "2023-06-01", "sale_price": 400000, "cost": 90000}
    state = client.post(f"/api/cases/{case}/edits", json=[{"path": "salaries", "value": [{"gross_salary": 1500000}]}, {"path": "sales", "value": [sale]}]).json()
    state = finish(client, case, state)
    assert state["form"]["form"] == "ITR-2" and state["result"]["final"]
    assert state["lines"]["new"]["long_term_gains"] == 310000
    assert state["lines"]["new"]["tax_at_special_rates"] == (310000 - 125000) * 125 // 1000  # s.112A: 12.5% above Rs 1.25 lakh
    assert all(w["adds_up"] is not False for g in ("new", "old") for w in state["workings"][g])


@pytest.mark.parametrize("form, make, compute", [("ITR-1", itr1_taxpayer, compute_itr1), ("ITR-2", with_gains, compute_itr2)])
def test_every_question_can_be_answered(form, make, compute):
    rng, seen = random.Random("asks"), 0
    for _ in range(150):
        t = make(rng)
        result = compute(t)
        for q in result["questions"] + result["doubts"]:
            for f in _with_fields(form, q)["inputs"]:
                seen += 1
                assert f["kind"] != "text" or "treaty" in f["path"] or f["can_be_none"], f
                put(build(form, t.model_dump(mode="json"), {}, []), f["path"], None)
    assert seen > 100
