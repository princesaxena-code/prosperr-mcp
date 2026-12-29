"""Whole cases through the API: upload, read, confirm, answer, compute, compare, feedback, run again."""
import json
import time
from concurrent.futures import ThreadPoolExecutor

import pytest
from fastapi.testclient import TestClient

from app.api.main import app
from app.db import Document, DocumentText, ExtractedValue, SessionMaker
from prosperr.engine import compute_itr1

from . import documents as d

ANSWERS = dict(filing_date="2026-07-20", residence="resident", business=False, fno=False, sold="none", crypto=False, foreign=False, director=False, unlisted=False,
               many_houses=False, losses=False, farm=0, special=False, rare=False)


@pytest.fixture(scope="module")
def client():
    return TestClient(app)


def new_case(client, label="Case 1", year="2025-26") -> int:
    return client.post("/api/cases", json={"label": label, "income_year": year}).json()["id"]


def upload(client, case, data, **form):
    data = data if isinstance(data, bytes) else data.encode() if isinstance(data, str) else json.dumps(data).encode()
    return client.post(f"/api/cases/{case}/documents", files={"file": ("x", data)}, data=form)


def wait(client, case, seconds=90) -> dict:
    for _ in range(seconds * 10):
        state = client.get(f"/api/cases/{case}").json()
        if all(x["status"] != "reading" for x in state["documents"]):
            return state
        time.sleep(0.1)
    raise AssertionError("still reading")


def accept_all(client, case) -> dict:
    ids = [v["id"] for x in client.get(f"/api/cases/{case}").json()["documents"] for v in x["values"]]
    return client.post(f"/api/cases/{case}/values", json={"ids": ids}).json()


def answer(client, case, **answers) -> dict:
    state = {}
    for question, value in answers.items():
        r = client.put(f"/api/cases/{case}/answers/{question}", json={"value": value})
        assert r.status_code == 200, r.text
        state = r.json()
    return state


def value_for(field: dict) -> dict:
    """What a user would enter: the basic pay from the payslip, a private employer, and "none" for the rest."""
    name = field["path"].rpartition(".")[2]
    typed = {"basic_plus_da": 700000, "employer_category": "other"}
    return {"path": field["path"], "value": typed[name]} if name in typed else {"path": field["path"], "none": True}


def finish(client, case, state) -> dict:
    """Answers the engine's questions with "none", confirms its doubts and approves the facts."""
    for _ in range(12):
        r = state["result"]
        assert not state["errors"], state["errors"]
        if r["final"]:
            return state
        if r["questions"] and r["questions"][0]["id"].startswith("approve") or not r["questions"]:
            state = client.post(f"/api/cases/{case}/confirm", json={"ids": [x["id"] for x in r["questions"] + r["doubts"]]}).json()
        else:
            edits = [value_for(f) for q in r["questions"] for f in q["inputs"]]
            response = client.post(f"/api/cases/{case}/edits", json=edits)
            assert response.status_code == 200, response.text
            state = response.json()
    raise AssertionError([x["ask"] for x in state["result"]["questions"] + state["result"]["doubts"]])


@pytest.fixture(scope="module")
def full(client):
    """A salaried person with all four documents, up to a final result."""
    case = new_case(client, "Salaried")
    for file in (d.form16(), d.form26as_text(), d.ais(), d.prefill()):
        assert upload(client, case, file).status_code == 200
    state = wait(client, case)
    assert [x["status"] for x in state["documents"]] == ["done"] * 4, state["documents"]
    read = state
    state = accept_all(client, case)
    state = answer(client, case, **ANSWERS)
    return case, read, finish(client, case, state)


def test_documents_to_tax(full):
    _, read, state = full
    assert [x["kind"] for x in read["documents"]] == ["form16", "form26as", "ais", "prefill"]
    values = [v for x in read["documents"] for v in x["values"]]
    assert {v["status"] for v in values if v["field"] != "residence"} <= {"agreed", "exact"}, [v for v in values if v["status"] == "check"]
    assert state["form"]["form"] == "ITR-1" and state["result"]["final"]
    # The same person typed in by hand. The deposit interest is in AIS twice and in 26AS once: it counts once.
    by_hand = compute_itr1.__globals__["Taxpayer"](
        date_of_birth="1990-06-15", filing_date="2026-07-20",
        salaries=[dict(gross_salary=1500000, other_exempt_allowances_old_regime_only=180000, professional_tax=2500, employer_nps_80ccd2=60000, basic_plus_da=700000)],
        other_sources=dict(savings_interest=18450, deposit_interest=62000, dividend=24500), deductions=dict(section_80c=165000),
        tds_tcs=138200, advance_tax=[dict(paid_on="2025-12-14", amount=15000)])
    expected = compute_itr1(by_hand)
    for regime in ("new", "old"):
        assert state["lines"][regime]["net_tax"] == expected[f"{regime}_regime"]["net_tax"]
        assert state["lines"][regime]["refund"] == expected[f"{regime}_regime"]["refund"]
        assert all(w["adds_up"] is not False for w in state["workings"][regime])
    assert any("80D" in n["text"] for n in state["notes"])  # Form 16 does not say for whom


def test_timeline_shows_both_readers(client, full):
    case, _, _ = full
    events = client.get(f"/api/cases/{case}/timeline").json()["events"]
    first = [e for e in events if e["document_id"] == events[0]["document_id"]]
    assert {"open", "recognise", "pdfplumber", "docling", "compare", "person", "sums", "ready"} <= {e["step"] for e in first}
    assert client.get(f"/api/cases/{case}/timeline?after={events[-1]['id']}").json()["events"] == []


def test_nothing_personal_is_stored(full):
    with SessionMaker() as s:
        everything = " ".join([*(t.text for t in s.query(DocumentText)), *(f"{v.text} {v.group} {v.value} {v.note}" for v in s.query(ExtractedValue))])
    assert "Gross Salary" in everything  # there is something to look at
    for secret in (d.PAN, "asha", "example", "sample street", "test parent", "9800000000", "1234 "):
        assert secret.lower() not in everything.lower().replace("12,34", ""), secret


def test_winman_feedback_and_rerun(client, full):
    case, _, state = full
    ours = state["lines"]["new"]
    url = f"/api/cases/{case}"
    assert client.put(f"{url}/winman/new", json={"lines": {"nonsense": 1}}).status_code == 422
    same = client.put(f"{url}/winman/new", json={"lines": {"total_income": ours["total_income"], "net_tax": ours["net_tax"]}}).json()["new"]
    assert same["state"] == "matched" and same["not_entered"] > 10
    assert client.post("/api/rerun").json()["cases"][0]["change"] == "same"
    other = client.put(f"{url}/winman/new", json={"lines": {"total_income": ours["total_income"] - 62000, "net_tax": ours["net_tax"] - 9672, "cess": ours["cess"] + 4},
                                                  "winman_version": "26.1"}).json()["new"]
    assert (other["state"], other["first_difference"]) == ("different", "total_income")
    assert {r["line"]: r["state"] for r in other["rows"]}["cess"] == "rounding"
    assert client.post(f"{url}/feedback", json={"regime": "new", "note": f"see {d.PAN}"}).status_code == 422
    sent = client.post(f"{url}/feedback", json={"regime": "new"}).json()
    assert sent["status"] == "new" and sent["winman"]["net_tax"] == ours["net_tax"] - 9672 and sent["inputs"]["salaries"][0]["gross_salary"] == 1500000
    client.post(f"{url}/edits", json=[{"path": "other_sources.other", "value": 5000}])  # a later change leaves the feedback as it was
    kept = client.get("/api/feedback").json()[0]
    assert kept["inputs"] == sent["inputs"] and kept["ours"] == sent["ours"]
    changed = client.patch(f"/api/feedback/{sent['id']}", json={"status": "fixed", "cause": "winman_entry"}).json()
    assert (changed["status"], changed["cause"]) == ("fixed", "winman_entry")
    assert client.patch(f"/api/feedback/{sent['id']}", json={"status": "gone"}).status_code == 422
    assert "Total income" in client.get("/api/feedback.csv").text


def test_a_change_that_breaks_a_match_is_reported(client, monkeypatch):
    case = new_case(client, "Broken later")
    state = answer(client, case, date_of_birth="1990-06-15", **ANSWERS)
    client.post(f"/api/cases/{case}/edits", json=[{"path": "salaries", "value": [{"gross_salary": 1500000}]}])
    state = client.get(f"/api/cases/{case}").json()
    client.put(f"/api/cases/{case}/winman/new", json={"lines": {"net_tax": state["lines"]["new"]["net_tax"]}})
    from prosperr import itr1
    real = itr1.tax_on_income
    monkeypatch.setattr(itr1, "tax_on_income", lambda *a: tuple(x + 500 for x in real(*a)))
    changes = {c["case"]: c["change"] for c in client.post("/api/rerun").json()["cases"]}
    assert changes["Broken later"] == "newly_different"


def test_files_that_cannot_be_used(client):
    case = new_case(client, "Problems")
    locked = d.ais(password="secret1")
    assert upload(client, case, locked).status_code == 200
    assert wait(client, case)["documents"][0]["status"] == "needs_password"
    upload(client, case, locked, password="wrong")
    assert "password" in wait(client, case)["documents"][0]["problem"]
    upload(client, case, locked, password="secret1")
    state = wait(client, case)
    assert len(state["documents"]) == 1 and state["documents"][0]["status"] == "done"
    assert {v["status"] for v in state["documents"][0]["values"]} == {"agreed"}
    assert upload(client, case, locked).status_code == 409
    upload(client, case, d.form26as_text(pan="ZZZPZ9999Z"))
    upload(client, case, d.form26as_text(year="2025-26"))
    upload(client, case, "hello")
    problems = [x["problem"] for x in wait(client, case)["documents"][1:]]
    assert "different person" in problems[0] and "2025-26" in problems[1] and "by hand" in problems[2]


def test_rename_a_case(client):
    case, other = new_case(client, "Before"), new_case(client, "Other")
    answer(client, case, business=False)
    kept = client.get(f"/api/cases/{case}").json()["questions"]
    renamed = client.patch(f"/api/cases/{case}", json={"label": "  After "})
    assert renamed.status_code == 200 and renamed.json()["label"] == "After" and renamed.json()["questions"] == kept
    for bad in ("ABCPE1234F", "1234 5678 9012", "   ", "", "x" * 61):
        assert client.patch(f"/api/cases/{case}", json={"label": bad}).status_code == 422
    names = {c["id"]: c["label"] for c in client.get("/api/cases").json()}
    assert names[case] == "After" and names[other] == "Other"
    assert client.patch("/api/cases/999999", json={"label": "x"}).status_code == 404


def test_only_this_computer(client):
    assert client.get("/api/cases", headers={"host": "evil.example"}).status_code == 403
    assert client.get("/api/cases", headers={"origin": "https://evil.example"}).status_code == 403


def test_three_cases_at_once(client):
    ids = [new_case(client, f"Many {i}") for i in range(3)]
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(lambda i: upload(client, i, d.form26as_text()), ids))
    for i in ids:
        assert wait(client, i)["documents"][0]["status"] == "done"
    with SessionMaker() as s:
        assert s.query(Document).filter(Document.case_id.in_(ids)).count() == 3


def test_a_large_upload_stays_in_memory(client, monkeypatch):
    import tempfile
    monkeypatch.setattr(tempfile.SpooledTemporaryFile, "rollover", lambda self: pytest.fail("written to disk"))
    case = new_case(client, "Large")
    assert upload(client, case, d.form26as_text() + "\r\n" + "^" * 3_000_000).status_code == 200
    assert wait(client, case)["documents"][0]["status"] == "done"
