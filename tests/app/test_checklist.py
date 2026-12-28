"""Whether the required information is there, and what the user is told if it is not."""
import pytest

from app.config import FINANCIAL_YEAR
from app.intake.checklist import AddedFile, checklist

from . import documents as d
from .test_flow import ANSWERS, accept_all, answer, client, finish, new_case, upload, wait  # noqa: F401

ASK = {"id": "house-1", "ask": "Does the person own a house?", "why": "Rent is taxable"}


def state(**changes) -> dict:
    result = {"final": True, "eligible": True, "issues": [], "questions": [], "doubts": []} | changes.pop("result", {})
    return dict(to_confirm=0, notes=[], questions=[], open_questions=[], answers={}, form={"form": "ITR-1", "can_compute": True}, errors=[], sales_missing=False, inputs={}, result=result) | changes


def file(kind="ais", status="done", problem="", fields=("gross_salary",), source=""):
    return AddedFile(kind, kind, source, status, problem, frozenset(fields))


def names(found: dict, kind: str) -> list[str]:
    return [i["name"] for i in found["items"] if i["state"] == kind]


ALL = [file("form16"), file("ais"), file("form26as")]


def test_nothing_missing():
    found = checklist(ALL, state())
    assert found["ready"] and found["needed"] == found["advised"] == 0 and len(names(found, "have")) == 6


@pytest.mark.parametrize("files, changes, words", [
    ([file(status="needs_password")], {}, "Password"),
    ([file(status="failed", problem="Another year")], {}, "Replace or remove"),
    ([file(status="reading")], {}, "still being read"),
    ([file("form16", fields=("tds",), source="MUMA12345B")], {}, "Part B of the Form 16 from MUMA12345B"),
    ([], dict(to_confirm=3), "Accept 3 figures"),
    ([], dict(sales_missing=True), "Sales that the AIS"),
    ([], dict(errors=["bad"]), "Correct a figure"),
    ([], dict(form={"form": "ITR-3", "can_compute": False}, result={"final": False}), "ITR-3"),
    ([], dict(result={"final": False, "questions": [ASK]}), "own a house"),
    ([], dict(result={"final": False, "doubts": [ASK]}), "own a house"),
    ([], dict(result={"final": False, "questions": [{**ASK, "id": "approve-1"}]}), "approval"),
    ([], dict(result={"final": False, "eligible": False, "issues": ["Too late"]}), "rules this return out"),
    ([], dict(open_questions=["farm"], questions=[{"id": "farm", "ask": "Income from farming?", "help": ""}], form=None, result={"final": False}), "farming"),
])
def test_each_gap_is_needed(files, changes, words):
    """Also when the tax itself says it is final: a file added later is not in it."""
    found = checklist([*ALL, *files], state(**changes))
    assert not found["ready"] and found["needed"] == 1 and words in names(found, "needed")[0]


def test_missing_documents_are_advised_but_do_not_block():
    found = checklist([], state(inputs={"salaries": [{"gross_salary": 5}]}))
    assert found["ready"] and [n[:7] for n in names(found, "advised")] == ["Form 16", "Annual ", "Form 26"]
    assert not any("Form 16" in n for n in names(checklist([], state()), "advised"))  # no sign of a salary
    assert "Form 16 from every employer" in names(checklist([file("ais", fields=("TDS-192",))], state()), "advised")


def test_notes_from_documents_are_passed_on_once():
    notes = [{"level": "missing", "text": "Tax deducted is from Form 16 only. Add 26AS"}, {"level": "missing", "text": "Rent of ₹5"}, {"level": "info", "text": "x"}]
    assert names(checklist([file("form16"), file("ais")], state(notes=notes)), "advised") == ["Form 26AS", "Rent of ₹5"]


def test_papers_to_compare_with():
    inputs = {"house_properties": [{"loan_interest": 9}], "salaries": [{"rent_paid": 9}]}
    found = checklist(ALL, state(inputs=inputs, answers={"sold": "other", "foreign": True}))
    papers = [i for i in found["items"] if i["state"] == "paper"]
    assert len(papers) == 4 and FINANCIAL_YEAR in papers[0]["why"] and found["ready"]


def test_a_case_from_empty_to_ready(client):  # noqa: F811
    case = new_case(client, "Checklist")
    empty = client.get(f"/api/cases/{case}").json()["checklist"]
    assert not empty["ready"] and "Date of birth?" in names(empty, "needed") and "Form 26AS" in names(empty, "advised")
    for x in (d.form16(), d.form26as_text(), d.ais(), d.prefill()):
        upload(client, case, x)
    assert any(n.startswith("Accept ") for n in names(wait(client, case)["checklist"], "needed"))
    accept_all(client, case)
    now = answer(client, case, **ANSWERS)
    assert now["checklist"]["needed"] == len(now["result"]["questions"]) + len(now["result"]["doubts"]) > 0
    done = finish(client, case, now)["checklist"]
    assert done["ready"] and done["needed"] == 0
