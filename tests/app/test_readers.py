"""Reading accuracy on made-up documents: the figures that went in must come out, and anything doubtful must be marked."""
import io
import random

import pypdfium2
import pytest
from PIL import Image

from app.readers import ais, form16, form26as, prefill
from app.readers.found import Check, Extract, Found
from app.reading import docling_reader, plumber
from app.reading.compare import compare
from app.reading.redact import hide, redact

from . import documents as d


def figures(extract) -> dict:
    return {(f.field, f.group): f.value for f in extract.found}


def both(reader, pdf) -> tuple[dict, list]:
    found, checks = compare({"pdfplumber": reader.read(plumber.read(pdf)), "docling": reader.read(docling_reader.read(pdf))})
    return {c.found.field: c for c in found}, checks


def random_form16(rng) -> dict:
    salary = rng.randrange(300000, 9000000)
    c = rng.randrange(1, 400000)
    return dict(salary=salary, perquisites=rng.choice([0, rng.randrange(1, 200000)]), hra=rng.choice([0, rng.randrange(1, salary // 4)]), professional_tax=rng.choice([0, 200, 2400, 2500]),
                d80c=(c, min(c, 150000)), d80d=rng.choice([0, rng.randrange(1, 75000)]), nps=rng.choice([0, rng.randrange(1, 100000)]), standard=rng.choice([50000, 75000]),
                quarters=tuple(rng.randrange(0, 300000) for _ in range(4)))


@pytest.mark.parametrize("seed", range(4))
def test_form16_random_figures(seed):
    rng = random.Random(f"form16 {seed}")
    for _ in range(5):
        x = random_form16(rng)
        extract = form16.read(plumber.read(d.form16(**x)))
        got = {field: v for (field, _), v in figures(extract).items()}
        expected = {"salary_17_1": x["salary"], "perquisites_17_2": x["perquisites"], "gross_salary": x["salary"] + x["perquisites"], "exempt_hra": x["hra"], "exempt_total": x["hra"],
                    "standard_deduction": x["standard"], "professional_tax": x["professional_tax"], "d80c": x["d80c"][0], "d80d": x["d80d"], "d80ccd2": x["nps"], "tds": sum(x["quarters"]),
                    "income_from_salary": x["salary"] + x["perquisites"] - x["hra"] - x["standard"] - x["professional_tax"]}
        assert got == {k: v for k, v in expected.items() if v}
        assert all(c.passed for c in extract.checks), extract.checks


def test_both_readers_agree_on_random_form16():
    rng = random.Random("both")
    for _ in range(3):
        found, _ = both(form16, d.form16(**random_form16(rng)))
        assert {c.status for c in found.values()} == {"agreed"}, [c for c in found.values() if c.status != "agreed"]


def test_ais_and_26as_random_figures():
    rng = random.Random("ais")
    for _ in range(5):
        savings, deposits, dividend, sale, tax = (rng.randrange(1, 3000000) for _ in range(5))
        got = figures(ais.read(plumber.read(d.ais(savings, deposits, dividend, sale, ((tax, "15-03-2026"),)))))
        assert sorted(got.values()) == sorted([1500000, deposits, savings, deposits, dividend, sale, tax])
        assert got["advance_tax", "2026-03-15"] == tax
        entries = [(d.TAN, "192", [("30-Jun-2025", savings, tax, "F"), ("30-Sep-2025", deposits, 7, "F")]), (d.TAN2, "194J", [("31-Mar-2026", dividend, 99, "F")])]
        for reading in (form26as.from_text(d.form26as_text(entries)), plumber.read(d.form26as_pdf(entries))):
            assert figures(form26as.read(reading)) == {("paid_tds", f"{d.TAN} 192"): savings + deposits, ("tds", f"{d.TAN} 192"): tax + 7,
                                                      ("paid_tds", f"{d.TAN2} 194J"): dividend, ("tds", f"{d.TAN2} 194J"): 99}


def test_unbooked_tax_is_left_out_and_marked():
    text = d.form26as_text([(d.TAN, "192", [("30-Jun-2025", 100000, 5000, "F"), ("30-Sep-2025", 100000, 4000, "U")])], tcs=[(d.TAN2, "206CQ", [("01-Oct-2025", 900000, 45000, "F")])])
    found = {c.found.field: c for c in compare({"text file": form26as.read(form26as.from_text(text))})[0]}
    assert found["tds"].found.value == 5000 and found["tds"].status == "check" and "4000" in found["tds"].note
    assert found["tcs"].found.value == 45000 and found["tcs"].status == "exact"


def test_wrong_sums_are_marked():
    found, checks = both(form16, d.form16(wrong_total=1000))
    assert found["tds"].status == "check" and "Quarters" in found["tds"].note
    assert found["gross_salary"].status == "agreed"
    found, checks = both(ais, d.ais(wrong_details=700))
    assert any(not c.passed for c in checks) and found["SFT-015"].status == "check"


def test_disagreement_and_single_sightings_are_marked():
    def one(value, *more):
        return Extract([Found("tds", "Tax", value, group="A"), *more], [Check("sum", True, ("tds",))])
    found = compare({"pdfplumber": one(100), "docling": one(700)})[0][0]
    assert (found.status, found.readings) == ("check", {"pdfplumber": 100, "docling": 700})
    found = compare({"pdfplumber": one(100, Found("d80c", "80C", 5)), "docling": one(100)})[0]
    assert [c.status for c in found] == ["agreed", "check"]


def test_a_scan_is_read_but_never_trusted():
    pages = pypdfium2.PdfDocument(d.form16())
    images = [pages[i].render(scale=2.5).to_pil().convert("RGB") for i in range(len(pages))]
    out = io.BytesIO()
    images[0].save(out, "PDF", save_all=True, append_images=images[1:], resolution=180)
    assert isinstance(images[0], Image.Image)
    assert not plumber.read(out.getvalue()).text.strip()
    found, _ = compare({"docling": form16.read(docling_reader.read(out.getvalue(), "", True))})
    got = {c.found.field: c.found.value for c in found}
    assert (got["gross_salary"], got["salary_17_1"], got["tds"], got["exempt_hra"]) == (1500000, 1450000, 132000, 180000)
    assert {c.status for c in found} == {"check"}


def test_personal_details_are_removed():
    text = "\n".join(redact(["Name of Assessee ASHA", "2 SAMPLE STREET", "PART-I - Details", f"1 X {d.PAN} 5,000.00", "Mobile 9812345678", "a@b.in 1234 5678 9012"]))
    assert "ASHA" not in text and "SAMPLE" not in text and "5,000.00" in text
    assert hide("ABCPE 1234F and ABCPE1234 F") == "[PAN] and [PAN]"  # as a scan can give it
    assert hide(f"{d.PAN} 9812345678 a@b.in 1234 5678 9012") == "[PAN] [phone] [email] [number]"


def test_prefill():
    found = {f.field: f.value for f in prefill.read(d.prefill()).found}
    assert found == {"date_of_birth": "1990-06-15", "residence": "resident", "savings_interest_hint": 18450}
