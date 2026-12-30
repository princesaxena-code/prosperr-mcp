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
from app.reading.rows import Reading, Row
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


def test_form16_leave_encashment_with_and_without_a_gap_in_the_section():
    for gap in ("", " "):
        found, checks = both(form16, d.form16(leave=234567, gap=gap))
        assert found["exempt_leave"].found.value == 234567 and found["exempt_leave"].status == "agreed"
        assert found["exempt_total"].found.value == 180000 + 234567 and all(c.passed for c in checks), checks


@pytest.mark.parametrize("field, words", [
    ("salary_17_1", "Salary as per provisions contained in section 17 (1)"), ("exempt_travel", "Travel concession or assistance under section 10 (5)"),
    ("exempt_gratuity", "Death-cum-retirement gratuity under section 10 (10)"), ("exempt_pension", "Commuted value of pension under section 10 (10A)"),
    ("exempt_hra", "House rent allowance under section 10 (13A)"), ("exempt_special", "Other special allowances under section 10 (14)"),
    ("standard_deduction", "Standard deduction under section 16 (ia)"), ("professional_tax", "Tax on employment under section 16 (iii)")])
def test_form16_sections_printed_with_a_gap(field, words):
    extract = form16.read(Reading("x", [Row(1, ["(a)", words, "4321.00"])], [], 1))
    assert {f.field: f.value for f in extract.found}[field] == 4321


def test_ais_and_26as_random_figures():
    rng = random.Random("ais")
    for _ in range(5):
        savings, deposits, dividend, sale, tax = (rng.randrange(1, 3000000) for _ in range(5))
        got = figures(ais.read(plumber.read(d.ais(savings, deposits, dividend, sale, ((tax, "15-03-2026"),)))))
        assert sorted(got.values()) == sorted([1500000, 1500000, deposits, savings, deposits, dividend, sale, tax])  # salary: the monthly and the yearly statement
        assert got["advance_tax", "2026-03-15"] == tax
        entries = [(d.TAN, "192", [("30-Jun-2025", savings, tax, "F"), ("30-Sep-2025", deposits, 7, "F")]), (d.TAN2, "194J", [("31-Mar-2026", dividend, 99, "F")])]
        for reading in (form26as.from_text(d.form26as_text(entries)), plumber.read(d.form26as_pdf(entries))):
            assert figures(form26as.read(reading)) == {("paid_tds", f"{d.TAN} 192"): savings + deposits, ("tds", f"{d.TAN} 192"): tax + 7,
                                                      ("paid_tds", f"{d.TAN2} 194J"): dividend, ("tds", f"{d.TAN2} 194J"): 99}


RENT = [(d.TAN2, "194I(b)", [("31-Mar-2026", 480000, 48000, "F")])]
CAR = [(d.TAN, "206CL", [("10-Oct-2025", 1200000, 12000, "F")]), (d.TAN2, "206CQ", [("05-Nov-2025", 900000, 45000, "F")])]


@pytest.mark.parametrize("make", [d.form26as_text, d.form26as_pdf])
def test_26as_sections_with_brackets_and_tax_collected(make):
    """One TAN both deducts and collects, as a bank does."""
    made = make([*d.ENTRIES, *RENT], tcs=CAR)
    extract = form26as.read(form26as.from_text(made) if isinstance(made, str) else plumber.read(made))
    got = figures(extract)
    assert got["tds", f"{d.TAN2} 194I(b)"] == 48000 and got["paid_tds", f"{d.TAN2} 194I(b)"] == 480000
    assert got["tcs", f"{d.TAN} 206CL"] == 12000 and got["tcs", f"{d.TAN2} 206CQ"] == 45000
    assert not [k for k in got if k[0].endswith("tds") and "206C" in k[1]] and all(c.passed for c in extract.checks), extract.checks


@pytest.mark.parametrize("make", [d.form26as_text, d.form26as_pdf])
def test_26as_tax_from_the_buyer_of_a_house(make):
    """Part IV is this person's credit. Part VIII is tax they deducted from someone else, so it is not."""
    without = make()
    made = make(sold=[d.SOLD_HOUSE], bought=[d.BOUGHT_HOUSE])
    before, after = (form26as.read(form26as.from_text(m) if isinstance(m, str) else plumber.read(m)) for m in (without, made))
    new = {k: v for k, v in figures(after).items() if k not in figures(before)}
    assert new == {("paid_tds", "AB12345678 194IA"): 6000000, ("tds", "AB12345678 194IA"): 60000}
    assert all(c.passed for c in after.checks), after.checks
    only_bought = make(bought=[d.BOUGHT_HOUSE])
    assert figures(form26as.read(form26as.from_text(only_bought) if isinstance(only_bought, str) else plumber.read(only_bought))) == figures(before)


def test_unbooked_tax_from_a_buyer_is_left_out_and_marked():
    house = (*d.SOLD_HOUSE[:4], [("06-Nov-2025", 40000, "F"), ("08-Dec-2025", 20000, "U")])
    found = {c.found.key: c for c in compare({"text file": form26as.read(form26as.from_text(d.form26as_text(sold=[house])))})[0]}
    tax = found["tds", "AB12345678 194IA"]
    assert tax.found.value == 40000 and tax.status == "check" and "20000" in tax.found.note + tax.note


def test_tax_collected_is_known_by_its_section_if_the_heading_is_lost():
    extract = form26as.read(plumber.read(d.form26as_pdf(tcs=CAR, collector="TAN of Deductor")))
    assert figures(extract)["tcs", f"{d.TAN} 206CL"] == 12000 and all(c.passed for c in extract.checks), extract.checks


def test_ais_lines_that_are_not_tds_tcs_or_sft():
    found, checks = both(ais, d.ais(rent=360000, turnover=777000, new_kind=4321))
    assert {k: found[k].found.value for k in ("TDS-ANN.II-HRA", "EXC-GSTR3B", "ABC-NEW(X)")} == {"TDS-ANN.II-HRA": 360000, "EXC-GSTR3B": 777000, "ABC-NEW(X)": 4321}
    assert all(c.passed for c in checks), checks  # their details are not added to the line above


def test_a_name_that_looks_like_a_code_stays_a_detail():
    assert ais.code_in(Row(1, ["1", "SRI-RAM TRADERS", "31/03/2026", "360,000", "Active"])) is None
    assert ais.code_in(Row(1, ["7", "ABC-NEW(X) A line of a new", "kind", "1", "4,321"])) == "ABC-NEW(X)"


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


def test_ais_tax_payments_by_year_and_day():
    """The AIS lists what was paid in the year, also for the year before. Two payments on one day both count."""
    pdf = d.ais(advance=((15000, "14/12/2025"), (680, "14/12/2025"), (9000, "10/03/2026")), late_tax=((50000, "15/09/2025"),))
    for reading in (plumber.read(pdf), docling_reader.read(pdf)):
        got = {f.field + " " + f.group: f.value for f in ais.read(reading).found if "tax" in f.field}
        assert got == {"advance_tax 2025-12-14": 15680, "advance_tax 2026-03-10": 9000, "tax_of_other_year 2024-25 2025-09-15": 52000}


def test_rows_without_a_bank_name_are_not_added_up():
    rows = [Row(1, [str(i), "SFT-016(SB)", "Interest income (SFT-016) - Savings", "", "1", v]) for i, v in ((1, "6,384"), (2, "5,756"))]
    assert sorted(f.value for f in ais.read(Reading("x", rows, [], 1)).found) == [5756, 6384]


SHARE = "Listed Equity Share"
SALES = (("12/03/2026", SHARE, "Short", 131000, 127500, 0, "Active"), ("01/08/2025", SHARE, "Long", 2085, 29925.4, 0, "Active"), ("01/08/2025", SHARE, "Long", 1390, 20800.4, 0, "Active"),
         ("01/08/2025", SHARE, "Long", 90000, 15000, 40000, "Active"), ("01/08/2025", SHARE, "Long", 70000, 8000, 20000, "Active"), ("05/08/2025", SHARE, "Long", 5000, 0, 0, "Active"),
         ("06/08/2025", SHARE, "Long", 777, 7, 0, "Inactive"))


def test_ais_sales():
    """Sales of one day and term are added up, but not those with a 2018 value. A sale that is no longer active is left out."""
    expected = {("2026-03-12 short", "price"): 131000, ("2026-03-12 short", "cost"): 127500, ("2025-08-01 long", "price"): 3475, ("2025-08-01 long", "cost"): 50726,
                ("2025-08-01 long 4", "price"): 90000, ("2025-08-01 long 4", "cost"): 15000, ("2025-08-01 long 4", "value_2018"): 40000,
                ("2025-08-01 long 5", "price"): 70000, ("2025-08-01 long 5", "cost"): 8000, ("2025-08-01 long 5", "value_2018"): 20000,
                ("2025-08-05 long", "price"): 5000, ("2025-08-05 long", "cost"): 0}
    pdf = d.ais(sales=SALES)
    extracts = {"pdfplumber": ais.read(plumber.read(pdf)), "docling": ais.read(docling_reader.read(pdf))}
    for e in extracts.values():
        assert {(f.group.split(" ", 1)[1], f.field.removeprefix("sale_")): f.value for f in e.found if f.field.startswith("sale_")} == expected
        assert all(c.passed for c in e.checks)
    found, _ = compare(extracts)
    assert [c.found.group.split(" ", 1)[1] for c in found if c.found.field.startswith("sale_") and c.status != "agreed"] == ["2025-08-05 long"]  # no cost


def test_sales_that_do_not_add_up_are_checked():
    rows = plumber.read(d.ais(sales=SALES)).rows
    lost = Reading("x", [r for r in rows if "90,000" not in r.text], [], 1)
    assert any(not c.passed and "sale_price" in c.fields for c in ais.read(lost).checks)


def test_other_sales_are_left_to_the_user():
    sales = (("12/03/2026", "Debenture", "Short", 50000, 40000, 0, "Active"), ("12/03/2026", SHARE, "Short", 1000, 900, 0, "Active"))
    got = [f.value for f in ais.read(plumber.read(d.ais(sales=sales))).found if f.field == "sale_price"]
    assert got == [1000]
