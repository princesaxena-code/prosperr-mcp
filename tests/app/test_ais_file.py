"""The AIS as the portal's encrypted JSON file."""
import random

import pytest

from app.readers import ais
from app.readers.years import year_of
from app.reading import ais_file
from app.reading.plumber import NeedsPassword, read

from . import documents as d
from .test_flow import client, new_case, upload, wait  # noqa: F401

PASSWORD = "abcpe1234f15061990"


def figures(extract) -> dict:
    return {(f.field, f.group): f.value for f in extract.found}


def test_same_figures_as_the_pdf():
    rng = random.Random("ais file")
    for _ in range(12):
        savings, deposits, dividend, sale, tax = (rng.randrange(1, 900000) for _ in range(5))
        content = ais_file.unlock(d.ais_file(savings=savings, deposits=deposits, dividend=dividend, sale=sale, advance=((tax, "15/03/2026"),)), PASSWORD)
        reading, summaries, changed = ais_file.reading(content)
        ours, pdf = ais.read_file(reading, summaries, changed), ais.read(read(d.ais(savings, deposits, dividend, sale, ((tax, "15-03-2026"),))))
        by_pdf = {k: v for k, v in figures(pdf).items() if not k[0].startswith("TDS")}
        assert figures(ours) == by_pdf and len(by_pdf) == 5
        assert all(c.passed for c in ours.checks) and summaries == 4
        assert ais.pan(reading) == d.PAN and year_of(reading.text) == "2026-27" and not changed


@pytest.mark.parametrize("typed", [PASSWORD, "ABCPE1234F15061990", f" {PASSWORD} "])
def test_password_as_people_type_it(typed):
    assert "partB" in ais_file.unlock(d.ais_file(), typed)


@pytest.mark.parametrize("typed", ["", "abcpe1234f", "abcpe1234f16061990", "15061990"])
def test_wrong_password(typed):
    with pytest.raises(NeedsPassword):
        ais_file.unlock(d.ais_file(), typed)


def test_other_files_are_not_taken_for_an_ais():
    for text in ("", "hello", "ab" * 32, d.form26as_text(), "ab" * 32 + "!" * 80, '{"a": 1}'):
        assert not ais_file.recognises(text)


def test_through_the_app(client):  # noqa: F811
    case = new_case(client, "AIS file")
    upload(client, case, d.ais_file())
    locked = wait(client, case)["documents"][0]
    assert (locked["status"], locked["kind"]) == ("needs_password", "ais")
    upload(client, case, d.ais_file(), password="wrong", replaces=locked["id"])
    assert "did not open" in wait(client, case)["documents"][0]["problem"]
    upload(client, case, d.ais_file(), password=PASSWORD)
    done, = wait(client, case)["documents"]
    assert done["status"] == "done" and not done["problem"]
    assert {v["label"]: v["value"] for v in done["values"]}["Savings interest"] == "18450"
    assert {v["status"] for v in done["values"] if v["field"].startswith("SFT")} <= {"exact"}


def test_a_section_not_understood_or_a_wrong_sum_is_shown(client):  # noqa: F811
    case = new_case(client, "Odd AIS")
    upload(client, case, d.ais_file(code="NEW CODE"), password=PASSWORD)
    odd = wait(client, case)["documents"][0]
    assert odd["values"] and {v["status"] for v in odd["values"]} == {"check"}
    case = new_case(client, "Bad sum")
    upload(client, case, d.ais_file(wrong_details=500), password=PASSWORD)
    bad = wait(client, case)["documents"][0]["values"]
    assert {v["status"] for v in bad if v["field"].startswith("SFT")} == {"check"}  # the advance tax is in no wrong sum


def test_another_year_is_refused(client):  # noqa: F811
    case = new_case(client, "Last year")
    upload(client, case, d.ais_file(year="2024-25"), password=PASSWORD)
    assert "assessment year 2025-26, the income of April 2024 to March 2025" in wait(client, case)["documents"][0]["problem"]


def test_tax_year_of_the_new_act_is_refused(client):  # noqa: F811
    """Tax year 2026-27 is the year after assessment year 2026-27's income."""
    case = new_case(client, "New Act")
    upload(client, case, d.ais_file(heading={"title": "x", "columnLabel": ["Tax Year (T.Y.)"], "columnData": ["2026-27"]}), password=PASSWORD)
    refused = wait(client, case)["documents"][0]
    assert refused["status"] == "failed" and not refused["values"]
    assert "tax year 2026-27, the income of April 2026 to March 2027" in refused["problem"] and "choose financial year 2025-26" in refused["problem"]


def test_a_file_without_a_year_or_with_changed_amounts_is_checked(client):  # noqa: F811
    for n, figures in enumerate((dict(heading={"title": "x"}, advance=()), dict(feedback=100))):
        case = new_case(client, f"Doubt {n}")
        upload(client, case, d.ais_file(**figures), password=PASSWORD)
        values = wait(client, case)["documents"][0]["values"]
        assert values and {v["status"] for v in values} == {"check"}


@pytest.mark.parametrize("text, expected", [
    ("Financial Year Assessment Year 2025-2026 2026-2027", "2026-27"), ("Financial Year 2025-26 Assessment Year 2026-27", "2026-27"),
    ("Assessment Year | From | To The Commissioner 2026-27", "2026-27"), ("Financial Year 2024-25", "2025-26"), ("Tax Year (T.Y.) 2026-27", "tax year 2026-27"),
    ("Tax Year 2026-2027 Financial Year", "tax year 2026-27"), ("Form 16 : 2026-27 Assessment Year : 2025-26 Financial Year : A NAME", "2026-27"),
    ("Form 16 : 2025-26 Assessment Year : 2024-25 Financial Year : A NAME", "2025-26"), ("Assessment Year : 2026-27 Financial Year : 2025-26", "2026-27"), ("Assessment Year 2026-29", None), ("no year", None)])
def test_years(text, expected):
    assert year_of(text) == expected


def test_an_unknown_file_does_not_look_read(client):  # noqa: F811
    case = new_case(client, "Unknown")
    upload(client, case, "hello")
    unknown = wait(client, case)["documents"][0]
    assert unknown["kind"] == "unknown" and unknown["problem"] and not unknown["values"]
    assert upload(client, case, "hello").status_code == 200 and len(wait(client, case)["documents"]) == 1  # sent again, it takes the old one's place
    steps = [e["step"] for e in client.get(f"/api/cases/{case}/timeline").json()["events"]]
    assert "person" not in steps
