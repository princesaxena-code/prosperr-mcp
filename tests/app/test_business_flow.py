"""ITR-3 and ITR-4 cases through the API, from the first answer to the computation sheet."""
import pytest

from .test_flow import ANSWERS, answer, client, finish, new_case  # noqa: F401

PRESUMED = {**ANSWERS, "filing_date": "2026-08-20", "business": True, "presumptive": True, "other_business": False}
BOOKS = {**ANSWERS, "filing_date": "2026-08-20", "business": True, "presumptive": False}


def edit(client, case, **values) -> dict:  # noqa: F811
    r = client.post(f"/api/cases/{case}/edits", json=[{"path": path.replace("__", "."), "value": value} for path, value in values.items()])
    assert r.status_code == 200, r.text
    return r.json()


def adds_up(state) -> bool:
    return all(w["adds_up"] is not False for own in state["workings"].values() for w in own)


def sheet_of(client, case):  # noqa: F811
    r = client.post(f"/api/cases/{case}/sheet", data={"regime": "new"})
    return r.status_code == 200 and r.content.startswith(b"%PDF")


def test_a_consultant_files_itr4(client):  # noqa: F811
    case = new_case(client, "Consultant")
    state = answer(client, case, date_of_birth="1990-06-15", **PRESUMED)
    assert state["form"]["form"] == "ITR-4" and not state["result"]["final"]
    ask = state["result"]["questions"][0]
    assert ask["id"] == "business_income" and not any(f["can_be_none"] for f in ask["inputs"])  # "none" is no answer to it
    assert not state["checklist"]["ready"] and any(ask["ask"] == i["name"] for i in state["checklist"]["items"])
    state = edit(client, case, presumptive__professions=[{"name": "Consulting", "receipts": 3000000, "received_in_cash": 0}])
    state = finish(client, case, state)
    new = state["lines"]["new"]
    assert state["result"]["final"] and new["income_from_business"] == 1500000 == new["total_income"] and new["net_tax"] == 109200  # 1,05,000 and cess
    assert adds_up(state) and sheet_of(client, case)


def test_a_trader_files_itr3(client):  # noqa: F811
    case = new_case(client, "Trader")
    state = answer(client, case, date_of_birth="1990-06-15", **{**ANSWERS, "fno": True})
    assert state["form"]["form"] == "ITR-3" and state["result"]["questions"][0]["id"] == "business_income"
    state = edit(client, case, salaries=[{"gross_salary": 2000000}], businesses=[{"name": "F&O", "kind": "business", "turnover": 900000, "net_profit": -300000}])
    state = finish(client, case, state)
    new = state["lines"]["new"]
    assert state["result"]["final"] and new["income_from_business"] == -300000 and new["total_income"] == 1925000  # no business loss against salary
    assert state["result"]["new_regime"]["losses_carried_forward"]["business"] == 300000
    assert adds_up(state) and sheet_of(client, case)


def test_a_firm_does_not_answer_for_the_trading(client):  # noqa: F811
    case = new_case(client, "Partner who trades")
    answer(client, case, date_of_birth="1990-06-15", **{**BOOKS, "fno": True})
    state = edit(client, case, firms=[{"name": "A & Co", "pay": 600000, "firm_is_audited": True}])
    assert state["result"]["questions"][0]["id"] == "business_income" and not state["result"]["final"]


def test_a_large_income_moves_from_itr4_to_itr3(client):  # noqa: F811
    case = new_case(client, "Above 50 lakh")
    answer(client, case, date_of_birth="1990-06-15", **PRESUMED)
    state = edit(client, case, salaries=[{"gross_salary": 4000000}], presumptive__professions=[{"name": "Law", "receipts": 4000000, "received_in_cash": 0}])
    assert state["form"]["form"] == "ITR-3" and any("50 lakh" in r for r in state["form"]["reasons"])
    state = finish(client, case, state)
    assert state["result"]["final"] and state["lines"]["new"]["income_from_business"] == 2000000 and adds_up(state)


@pytest.mark.parametrize("answers, entered, form", [
    (PRESUMED, {"presumptive__businesses": [{"name": "Shop", "turnover": 5000000, "received_in_cash": 1000000, "received_through_bank": 4000000}], "presumptive__earns_commission_or_brokerage": False}, "ITR-4"),
    (BOOKS, {"businesses": [{"name": "Shop", "kind": "business", "turnover": 5000000, "net_profit": 320000}]}, "ITR-3")])
def test_the_year_2026_27(client, answers, entered, form):  # noqa: F811
    """The same screens for the 2025 Act: 8% of 10 lakh and 6% of 40 lakh is the profit of the first."""
    case = new_case(client, "Next year", "2026-27")
    answer(client, case, date_of_birth="1990-06-15", **{**answers, "filing_date": "2027-07-20"})
    state = finish(client, case, edit(client, case, **entered))
    assert state["form"]["form"] == form and state["lines"]["new"]["income_from_business"] == 320000 and adds_up(state) and sheet_of(client, case)
