"""What the advisor changes is saved, changes the tax, and is what the sheet prints."""
from io import BytesIO

import pdfplumber
import pytest

from app.intake.corrections import newest_first
from app.output.sheet import indian

from . import documents as d
from .test_flow import ANSWERS, accept_all, answer, client, finish, new_case, upload, wait  # noqa: F401 (client is a fixture)


@pytest.fixture(scope="module")
def case(client):  # noqa: F811
    number = new_case(client, "Edits")
    for file in (d.form16(), d.form26as_text(), d.ais(), d.prefill()):
        upload(client, number, file)
    wait(client, number)
    accept_all(client, number)
    finish(client, number, answer(client, number, **ANSWERS))
    return number


def change(client, case, field, amount) -> dict:  # noqa: F811
    state = client.get(f"/api/cases/{case}").json()
    v = next(v for x in state["documents"] for v in x["values"] if v["field"] == field)
    return client.post(f"/api/cases/{case}/values", json={"ids": [v["id"]], "corrected": str(amount)}).json()


def sheet_has(client, case, *amounts) -> None:  # noqa: F811
    pdf = client.post(f"/api/cases/{case}/sheet", data={"regime": "new"}).content
    with pdfplumber.open(BytesIO(pdf)) as pages:
        text = "\n".join(p.extract_text() for p in pages.pages)
    for amount in amounts:
        assert indian(amount) in text, amount


def test_the_latest_change_counts_wherever_it_is_made(client, case):  # noqa: F811
    start = client.get(f"/api/cases/{case}").json()
    corrected = change(client, case, "gross_salary", 1600000)
    assert corrected["lines"]["new"]["net_tax"] > start["lines"]["new"]["net_tax"] and corrected["told"] is None
    sheet_has(client, case, 1600000, corrected["lines"]["new"]["net_tax"])

    salary = corrected["inputs"]["salaries"][0]
    client.post(f"/api/cases/{case}/edits", json=[{"path": "salaries", "value": [salary | {"gross_salary": 1700000, "professional_tax": 1000}]}])
    typed = client.get(f"/api/cases/{case}").json()  # as after closing and opening the case
    assert typed["inputs"]["salaries"][0]["gross_salary"] == 1700000 and "typed in" in typed["origins"]["salaries[1].gross_salary"]
    sheet_has(client, case, 1700000, typed["lines"]["new"]["net_tax"])

    again = change(client, case, "gross_salary", 1800000)
    assert again["inputs"]["salaries"][0]["gross_salary"] == 1800000 and again["inputs"]["salaries"][0]["professional_tax"] == 1000
    sheet_has(client, case, 1800000, again["lines"]["new"]["net_tax"])


def test_a_part_of_the_salary_moves_the_gross(client, case):  # noqa: F811
    change(client, case, "gross_salary", 1500000)
    state = change(client, case, "salary_17_1", 1550000)
    assert state["inputs"]["salaries"][0]["gross_salary"] == 1600000 and state["told"] is None


def test_a_change_without_effect_says_so(client, case):  # noqa: F811
    assert "the tax is the same" in change(client, case, "standard_deduction", 60000)["told"]["text"]


def test_rows_that_do_not_match_are_left_alone():
    typed = [["salaries", [{"gross_salary": 5}, {"gross_salary": 6}]]]
    assert newest_first(typed, {"salaries": [{"gross_salary": 1}]}, {"salaries": [{"gross_salary": 2}]}) == (typed, False)
    assert newest_first([["tds_tcs", 5]], {"tds_tcs": 1}, {"tds_tcs": 2}) == ([["tds_tcs", 2]], True)
    assert newest_first([["advance_tax", []]], {"tds_tcs": 1}, {"tds_tcs": 2}) == ([["advance_tax", []]], True)
