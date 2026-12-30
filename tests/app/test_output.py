"""The sheet and the return file through the API. What the user types there must not stay anywhere."""
import json

import pytest
from fastapi.testclient import TestClient

from app.api import output
from app.api.main import app
from app.db import Log, LogDetail, SessionMaker

from .filing import SOFTWARE, answer
from .test_flow import ANSWERS, answer as answer_question, new_case

PAN, NAME = "ABCPE1234F", "Invented Person"
FIGURES = [{"path": "other_sources", "value": {"deposit_interest": 900000}}, {"path": "tds_tcs", "value": 50000}]


@pytest.fixture
def case(monkeypatch):
    monkeypatch.setenv("SOFTWARE_ID", SOFTWARE)
    monkeypatch.setenv("LOG_DETAILS", "on")
    client = TestClient(app, raise_server_exceptions=False)
    number = new_case(client)
    answer_question(client, number, **ANSWERS, date_of_birth="1985-05-05")
    assert client.post(f"/api/cases/{number}/edits", json=FIGURES).status_code == 200
    return client, number


def kept() -> str:
    with SessionMaker() as s:
        return json.dumps([[x.detail for x in s.query(Log)], [x.data for x in s.query(LogDetail)]])


def test_the_sheet(case):
    client, number = case
    made = client.post(f"/api/cases/{number}/sheet", data={"regime": "new", "name": NAME, "pan": PAN})
    assert made.status_code == 200 and made.content.startswith(b"%PDF")
    assert client.post(f"/api/cases/{number}/sheet", data={"regime": "new", "pan": "ABC"}).status_code == 422
    assert client.post(f"/api/cases/{number}/sheet", data={"regime": "best"}).status_code == 422
    assert PAN not in kept() and NAME not in kept()


def test_the_return_file(case):
    client, number = case
    typed = {}
    for _ in range(12):
        made = client.post(f"/api/cases/{number}/return-file", data={"regime": "new", "typed": json.dumps(typed)}).json()
        asked = [q for q in made["missing"] if not q["optional"] and q["key"] not in typed]
        if not asked:
            break
        assert made["file"] is None
        typed |= {q["key"]: answer(q) for q in asked}
    assert PAN in typed.values() and PAN not in kept()
    assert made["faults"] == [] and made["ready"] == (not made["case"] and not made["cannot"])


def test_a_wrong_file_and_an_empty_case(case):
    client, number = case
    for data in (b"%PDF", b"[]", b'{"a": 1}'):
        assert client.post(f"/api/cases/{number}/return-file", data={"regime": "new"}, files={"prefilled": ("x.json", data)}).status_code == 422
    assert client.post(f"/api/cases/{new_case(client)}/return-file", data={"regime": "new"}).status_code == 409


def test_a_crash_does_not_log_what_was_typed(case, monkeypatch):
    client, number = case

    def crash(*_):
        raise KeyError(PAN)
    monkeypatch.setattr(output, "make", crash)
    assert client.post(f"/api/cases/{number}/return-file", data={"regime": "new", "typed": json.dumps({"pan": PAN})}).status_code == 500
    assert "KeyError" in kept() and PAN not in kept()
