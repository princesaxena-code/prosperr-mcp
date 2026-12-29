"""Each case belongs to one year, chosen when it is made. Nothing of another year can get into it."""
import re

from prosperr.engine import compute_itr1
from prosperr.models import Taxpayer

from . import documents as d
from .test_flow import ANSWERS, accept_all, answer, client, finish, new_case, upload, wait  # noqa: F401

NEXT = ANSWERS | dict(date_of_birth="1990-06-15", filing_date="2027-07-20")


def test_the_year_has_to_be_chosen(client):  # noqa: F811
    assert client.post("/api/cases", json={"label": "No year"}).status_code == 422
    assert client.post("/api/cases", json={"label": "Wrong year", "income_year": "2024-25"}).status_code == 422


def test_the_year_cannot_be_changed_later(client):  # noqa: F811
    case = new_case(client, "Fixed year", "2026-27")
    assert client.post(f"/api/cases/{case}/edits", json=[{"path": "income_year", "value": "2025-26"}]).status_code == 422
    assert client.get(f"/api/cases/{case}").json()["income_year"] == "2026-27"


def test_a_document_of_the_year_before_is_refused(client):  # noqa: F811
    case = new_case(client, "Old papers", "2026-27")
    upload(client, case, d.form26as_text(), password="")
    upload(client, case, d.form16())
    for document in wait(client, case)["documents"]:
        assert document["status"] == "failed" and not document["values"]
        assert "This return is for April 2026 to March 2027. On the portal, choose tax year 2026-27" in document["problem"]


def test_a_new_document_is_refused_in_an_old_case(client):  # noqa: F811
    case = new_case(client, "New papers", "2025-26")
    upload(client, case, d.form26as_text(year="2027-28"))
    assert "choose financial year 2025-26" in wait(client, case)["documents"][0]["problem"]


def test_a_new_year_case_by_hand(client):  # noqa: F811
    """Typed in full, as nobody has seen the new year's documents yet. Every section on the screen is one of the new Act."""
    case = new_case(client, "Next year", "2026-27")
    state = answer(client, case, **NEXT)
    assert "Apr 2026 to Mar 2027" in str(state["questions"]) and "2025" not in str(state["questions"])
    state = client.post(f"/api/cases/{case}/edits", json=[{"path": "salaries", "value": [dict(gross_salary=1575000, employer_category="other", basic_plus_da=700000)]}]).json()
    state = finish(client, case, state)
    result = state["result"]
    assert (state["income_year"], result["tax_year"], result["new_regime"]["net_tax"]) == ("2026-27", "2026-27", 109200)
    assert result["new_regime"]["net_tax"] == compute_itr1(Taxpayer(**state["inputs"]))["new_regime"]["net_tax"]
    shown = re.sub(r"\w*_\w*", "", str([state["workings"], state["checklist"], result, state["questions"]]))  # without the names of fields
    for old in ("87A", "234A", "234B", "234F", "115BAC", "Form 26AS", "Form 16 ", "Jul 2026", "Chapter VI-A", "80CCD1"):
        assert old not in shown, old
    assert "s.202(1)" in shown and "by 31 Mar 2027" in shown
    assert next(c for c in client.get("/api/cases").json() if c["id"] == case)["income_year"] == "2026-27"


def test_field_help_is_in_the_words_of_the_year(client):  # noqa: F811
    old, new = (str(client.get("/api/schema/ITR-2", params={"income_year": y}).json()) for y in ("2025-26", "2026-27"))
    assert "for 80EE" in old and "s.130 (earlier 80EE)" in new and "s.130" not in old
