"""The logs: what is written, that nothing about the client gets in, and the copy to a real PostgreSQL server."""
import json
import os
import shutil
import socket
import subprocess
import tempfile

import pytest
from sqlalchemy import create_engine, text

from app import config
from app.db import Log, LogDetail, SessionMaker
from app.logs import online
from app.logs.record import place, write
from app.reading import docling_reader, pipeline

from . import documents as d
from .test_flow import ANSWERS, accept_all, answer, client, finish, new_case, upload, wait  # noqa: F401


def entries(**where) -> list[Log]:
    with SessionMaker() as s:
        return s.query(Log).filter_by(**where).order_by(Log.id).all()


def test_a_whole_case_is_logged_without_client_data(client):  # noqa: F811
    case = new_case(client, "Nickname Zebra")
    for file in (d.form26as_text(), d.prefill()):
        upload(client, case, file)
    wait(client, case)
    accept_all(client, case)
    state = answer(client, case, **ANSWERS)
    client.post(f"/api/cases/{case}/edits", json=[{"path": "no_such_field", "value": d.PAN}])
    finish(client, case, state)
    client.put(f"/api/cases/{case}/winman/new", json={"lines": {"net_tax": 987654}})
    client.post(f"/api/cases/{case}/feedback", json={"regime": "new", "note": "secret note"})
    found = entries(case_id=case)
    assert {"new_case", "upload", "file_read", "settle_values", "answer", "edit", "confirm", "tax_computed", "put_winman", "send_feedback"} <= {x.action for x in found}
    assert [x.level for x in found if x.action == "edit" and x.status == 422] == ["warning"]
    read = [x for x in found if x.action == "file_read"]
    assert {x.detail["kind"] for x in read} == {"form26as", "prefill"} and all(x.seconds is not None and x.detail["figures"] > 0 for x in read)
    everything = json.dumps([[x.action, x.level, x.detail, x.engine_version] for x in found])
    for private in (d.PAN, d.TAN, d.TAN2, "Zebra", "Asha", "1990", "1500000", "987654", "138200", "secret note", "INVENTED"):
        assert private not in everything, private


def test_only_known_fields_are_kept():
    write("file_read", kind="ABCPE1234F", figures=1500000, name="Asha", place=["Asha Example"], reason="see ABCPE1234F", pages=3)
    assert entries()[-1].detail == {"pages": 3}


def test_a_crash_is_logged_by_place_and_never_by_message(client, monkeypatch):  # noqa: F811
    def broken(*_):
        raise ValueError(f"cannot read {d.PAN} 1500000")
    monkeypatch.setattr(pipeline.form26as, "read", broken)
    case = new_case(client, "Crash")
    upload(client, case, d.form26as_text())
    assert wait(client, case)["documents"][0]["status"] == "failed"
    log = entries(case_id=case, action="file_read")[-1]
    assert (log.level, log.detail["reason"], log.detail["error"]) == ("error", "crashed", "ValueError")
    assert any(p.startswith("app/reading/pipeline.py:") for p in log.detail["place"]) and d.PAN not in json.dumps(log.detail)

    monkeypatch.setattr("app.api.main.work", broken)
    response = client.get(f"/api/cases/{case}")
    assert response.status_code == 500 and "Logs page" in response.json()["detail"]
    log = entries(case_id=case, status=500)[-1]
    assert log.level == "error" and log.detail["error"] == "ValueError" and d.PAN not in json.dumps(log.detail)


def test_a_failed_second_reader_is_logged(client, monkeypatch):  # noqa: F811
    monkeypatch.setattr(docling_reader, "read", lambda *_: 1 / 0)
    case = new_case(client, "One reader")
    upload(client, case, d.form26as_pdf())
    document = wait(client, case)["documents"][0]
    assert document["status"] == "done" and {v["status"] for v in document["values"]} == {"check"}
    assert entries(case_id=case, action="reader")[0].detail["error"] == "ZeroDivisionError"


def test_locked_and_wrong_files_give_their_reason(client):  # noqa: F811
    case = new_case(client, "Reasons")
    upload(client, case, d.ais(password="secret1"))
    upload(client, case, d.form26as_text(year="2025-26"))
    upload(client, case, "hello")
    wait(client, case)
    assert sorted(x.detail["reason"] for x in entries(case_id=case, action="file_read")) == ["locked", "not_supported", "other_year"]


def test_logs_outlive_their_case_and_can_be_filtered(client):  # noqa: F811
    case = new_case(client, "Gone")
    client.get(f"/api/cases/{case}/nothing")
    client.delete(f"/api/cases/{case}")
    page = client.get(f"/api/logs?case_id={case}").json()
    assert [x["action"] for x in page["logs"]][0] == "Case deleted" and page["online"]["connected"] is False
    assert all(x["level"] != "info" for x in client.get("/api/logs?level=problems").json()["logs"])


def test_settings_file(monkeypatch):
    monkeypatch.delenv("LOGS_DATABASE_URL", raising=False)
    path = config.DATA / "settings.env"
    path.write_text("# a note\nLOGS_DATABASE_URL = 'postgresql://u:p@h/db?a=b'\n")
    assert config.setting("LOGS_DATABASE_URL") == "postgresql://u:p@h/db?a=b"
    path.unlink()
    assert config.setting("LOGS_DATABASE_URL") == ""


def test_the_link_is_encrypted_and_never_shown(monkeypatch):
    assert online.connect("postgres://u:p@db.example.com/x").url.query["sslmode"] == "require"
    assert online.connect("postgresql://u:p@db.example.com/x?sslmode=disable").url.query["sslmode"] == "require"
    assert online.connect("postgresql://u:p@db.example.com/x?sslmode=verify-full").url.query["sslmode"] == "verify-full"
    for link in ("hunter2 not a link", "mysql://u:hunter2@h/x", "postgresql://u:hunter2@127.0.0.1:1/x"):
        monkeypatch.setenv("LOGS_DATABASE_URL", link)
        assert online.attempt() is False
        assert online.status()["problem"] and "hunter2" not in json.dumps(online.status())


@pytest.fixture(scope="module")
def server():
    if not shutil.which("initdb"):
        pytest.skip("PostgreSQL is not installed")
    folder = tempfile.mkdtemp(prefix="pg", dir="/tmp")
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    environment = {**os.environ, "LC_ALL": "C"}  # without it the server does not start on some Macs
    subprocess.run(["initdb", "-D", f"{folder}/data", "-U", "app", "-A", "trust", "-E", "UTF8"], check=True, capture_output=True, env=environment)
    control = ["pg_ctl", "-D", f"{folder}/data", "-w", "-o", f"-p {port} -c listen_addresses=127.0.0.1 -k {folder}", "-l", f"{folder}/log"]
    subprocess.run([*control, "start"], check=True, capture_output=True, env=environment)
    yield f"postgresql://app@127.0.0.1:{port}/postgres", control, environment
    subprocess.run(["pg_ctl", "-D", f"{folder}/data", "-m", "immediate", "stop"], capture_output=True)
    shutil.rmtree(folder)


def test_logs_reach_a_real_server_once_each_and_wait_when_it_is_down(server, monkeypatch):
    link, control, environment = server
    monkeypatch.setenv("LOGS_DATABASE_URL", link)
    look = create_engine(link.replace("postgresql", "postgresql+psycopg"))

    def there() -> int:
        with look.connect() as c:
            return c.scalar(text("select count(*) from prosperr.logs"))
    for i in range(450):  # more than two batches
        write("file_read", pages=i, kind="form16")
    assert online.attempt() and online.status()["waiting"] == 0
    assert there() == len(entries())
    with look.connect() as c:
        row = c.execute(text("select * from prosperr.logs order by at desc limit 1")).mappings().one()
    assert row["detail"] == {"pages": 449, "kind": "form16"} and row["computer"] == config.computer() and row["at"].tzinfo

    with SessionMaker() as s:  # as if the app stopped between sending and noting it
        s.query(Log).filter(Log.id > entries()[-10].id).update({"sent": False})
        s.commit()
    assert online.attempt() and there() == len(entries())

    look.dispose()
    subprocess.run([*control, "-m", "immediate", "stop"], check=True, capture_output=True)
    write("answer")
    assert online.attempt() is False
    assert online.status()["waiting"] == 1 and "could not be reached" in online.status()["problem"]
    subprocess.run([*control, "start"], check=True, capture_output=True, env=environment)
    assert online.attempt() and online.status()["waiting"] == 0 and online.status()["problem"] == "" and there() == len(entries())


def details(client, case, action) -> list[dict]:  # noqa: F811
    return [client.get(f"/api/logs/{x['id']}").json() for x in client.get(f"/api/logs?case_id={case}").json()["logs"] if x["full"] and x["action"] == action]


def test_detailed_logs_keep_everything_but_passwords(client, monkeypatch):  # noqa: F811
    monkeypatch.setenv("LOG_DETAILS", "on")
    case = new_case(client, "Detailed")
    client.post(f"/api/cases/{case}/documents", files={"file": ("Asha form 16.pdf", d.form16())})
    client.post(f"/api/cases/{case}/documents", files={"file": ("ais.pdf", d.ais(password="hunter2pw"))}, data={"password": "hunter2pw"})
    client.post(f"/api/cases/{case}/documents", files={"file": ("ais2.pdf", d.ais(password="hunter3pw"))}, data={"password": "wrongpw99"})
    upload(client, case, d.prefill())
    wait(client, case)
    read = {x["file"]: x for x in details(client, case, "File read")}
    form16 = read["Asha form 16.pdf"]
    assert form16["pan"] == d.PAN and form16["compared"] and all(form16[r]["figures"] and form16[r]["table_rows"] for r in ("pdfplumber", "docling"))
    assert d.PAN in json.dumps(form16["pdfplumber"]) and read["x"]["content"] == json.loads(json.dumps(d.prefill()))
    assert {x["file"] for x in details(client, case, "File added")} == {"Asha form 16.pdf", "ais.pdf", "ais2.pdf", "x"}

    accept_all(client, case)
    state = answer(client, case, **ANSWERS)
    assert {"value": "2026-07-20"} in [x["sent"] for x in details(client, case, "Question answered")]
    client.post(f"/api/cases/{case}/edits", json=[{"path": "no_such_field", "value": 5}])
    refused = details(client, case, "Figures typed in")[0]
    assert refused["sent"][0]["path"] == "no_such_field" and "Unknown field" in refused["answer"]["detail"]
    finish(client, case, state)
    run = details(client, case, "Tax computed")[0]
    assert run["inputs"] and run["result"]["final"] is True

    with SessionMaker() as s:
        kept = json.dumps([x.data for x in s.query(LogDetail).filter_by(case_id=case)])
        assert not any(p in kept for p in ("hunter2pw", "hunter3pw", "wrongpw99"))
        assert d.PAN not in json.dumps([x.detail for x in s.query(Log).filter_by(case_id=case)])  # these go online
    client.delete(f"/api/cases/{case}")
    with SessionMaker() as s:
        assert s.query(LogDetail).filter_by(case_id=case).count() == 0


def test_detailed_errors_keep_the_message(client, monkeypatch):  # noqa: F811
    monkeypatch.setenv("LOG_DETAILS", "on")
    case = new_case(client, "Whole error")

    def broken(*_):
        raise ValueError(f"cannot read {d.PAN}")
    monkeypatch.setattr("app.api.main.work", broken)
    client.get(f"/api/cases/{case}")
    found = details(client, case, "Page request") + details(client, case, "state")
    assert any(f"ValueError: cannot read {d.PAN}" in x["error"] and "Traceback" in x["error"] for x in found)


def test_details_are_off_unless_switched_on(client):  # noqa: F811
    case = new_case(client, "Plain")
    assert not any(x["full"] for x in client.get(f"/api/logs?case_id={case}").json()["logs"])
    with SessionMaker() as s:
        assert s.query(LogDetail).filter_by(case_id=case).count() == 0


def test_details_go_online_only_when_switched_on_and_leave_with_their_case(server, client, monkeypatch):  # noqa: F811
    link, _, _ = server
    monkeypatch.setenv("LOGS_DATABASE_URL", link)
    monkeypatch.setenv("LOG_DETAILS", "on")
    look = create_engine(link.replace("postgresql", "postgresql+psycopg"))

    def there(case) -> list:
        with look.connect() as c:
            return [x[0] for x in c.execute(text("select data from prosperr.log_details where case_id = :c"), {"c": case})]
    keep, gone = new_case(client, "Kept"), new_case(client, "Deleted")
    for case in (keep, gone):
        upload(client, case, d.form26as_text())
        wait(client, case)
    assert online.attempt() and there(gone) == []  # off: not sent, and still here

    monkeypatch.setenv("LOG_DETAILS_ONLINE", "on")
    write("reader", case_id=keep, full={"text": "odd \x00 and \ud800 characters"})
    assert online.status()["waiting"] > 0
    assert online.attempt() and online.status()["waiting"] == 0, online.status()
    with SessionMaker() as s:
        assert len(there(gone)) == s.query(LogDetail).filter_by(case_id=gone).count() > 0
    assert d.PAN in json.dumps(there(gone)) and d.PAN in json.dumps(there(keep))

    kept = len(there(keep))
    client.delete(f"/api/cases/{gone}")
    assert len(there(gone)) > 0  # until the next sending
    again = new_case(client, "Same number")
    client.put(f"/api/cases/{again}/answers/farm", json={"value": 0})
    assert online.attempt()
    assert d.PAN not in json.dumps(there(gone)) and len(there(keep)) == kept
    assert again != gone or len(there(again)) == 2  # the new case keeps its own
    look.dispose()


def test_place_names_our_code_and_the_library():
    try:
        json.loads("{")
    except ValueError as e:
        found = place(e)
    assert found[0].startswith("tests/app/test_logs.py:") and found[-1].startswith("json/")
