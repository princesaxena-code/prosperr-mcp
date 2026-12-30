"""What a PDF reader can do to a table: join cells, lose rows, put words of the next line into a cell. All figures are made up."""
import io
from types import SimpleNamespace as Fake

import pypdfium2
import pytest

from app.readers import ais, form16
from app.readers.found import Check, Extract, Found
from app.reading import docling_reader, pipeline
from app.reading.compare import compare
from app.reading.rows import Reading, Row

from . import documents as d


def reading(*rows) -> Reading:
    return Reading("x", [Row(1, list(r)) for r in rows], [], 1)


def sales(extract) -> dict:
    return {(f.group, f.field.removeprefix("sale_")): f.value for f in extract.found if f.field.startswith("sale_")}


QUARTERS = (["Q1 ABCDEFGH", "", "500000.00", "60000.00", "", "60000.00"], ["Q2 ABCDEFGI", "", "400000.00", "", "", "50000.00", "50000.00"])


@pytest.mark.parametrize("total", [
    ["Total (Rs.)", "(The deductor to provide", "900000.00 payment wise details of tax", "110000.00 deducted and deposited with respect", "", "110000.00 deductee)"],
    ["", "900000.00", "110000.00", "110000.00"]], ids=["words of the next line", "a scan lost the word Total"])
def test_tax_deducted_with_a_broken_total_row(total):
    extract = form16.read(reading(*QUARTERS, total))
    assert {f.field: f.value for f in extract.found}["tds"] == 110000 and all(c.passed for c in extract.checks)


def test_a_row_that_is_not_the_sum_is_not_taken_for_the_total():
    assert "tds" not in {f.field for f in form16.read(reading(*QUARTERS, ["", "900000.00", "110001.00", "110001.00"])).found}


def test_first_quarter_and_gross_salary_misread_in_a_scan():
    extract = form16.read(reading(["QI", "500000.00", "60000.00", "60000.00"], QUARTERS[1], ["Total", "900000.00", "110000.00", "110000.00"],
                                  ["(a)", "Salary as per provisions contained in section 17(1)", "900000.00"], ["(a)", "Total", "900000.00"]))
    assert {f.field: f.value for f in extract.found} == {"tds": 110000, "salary_17_1": 900000, "gross_salary": 900000} and all(c.passed for c in extract.checks)


def _document(tables: list, texts: list):
    """Docling's result: tables as (top, cells), texts as (left, top, words). Heights count from the bottom of the page."""
    def at(left, right, top, bottom):
        return [Fake(page_no=1, bbox=Fake(l=left, r=right, t=top, b=bottom))]
    grid = [Fake(prov=at(0, 500, top, top - 10 * len(cells)), data=Fake(grid=[[Fake(text=c, start_row_offset_idx=i, start_col_offset_idx=j) for j, c in enumerate(r)]
                                                                            for i, r in enumerate(cells)])) for top, cells in tables]
    return Fake(tables=grid, pages=[1], texts=[Fake(text=w, prov=at(x, x + 40, y, y - 8)) for x, y, w in texts])


def test_text_of_a_table_that_was_not_taken_apart_comes_in_page_order(monkeypatch):
    document = _document([(800, [["first", "table"]]), (700, [[""]]), (500, [["last", "table"]])], [(200, 650, "500000.00"), (10, 650, "Q1"), (300, 650, "60000.00"), (10, 600, "alone"), (10, 797, "inside")])
    monkeypatch.setattr(docling_reader, "_converter", lambda *_: Fake(convert=lambda _: Fake(document=document)))
    assert [r.cells for r in docling_reader.read(b"").rows] == [["first", "table"], ["Q1", "500000.00", "60000.00"], ["last", "table"]]


SHARES = ["5", "SFT-17-LES(M)", "Sale of listed equity share (Depository)", "INVENTED DEPOSITORY LIMITED", "3", "6,000.00"]
SOLD = (["1", "10/11/2025", "INVENTED MOTORS", "Listed Equity Share", "Market", "Market", "Long term", "2.00", "500.00", "1,000", "700.40", "300.00", "600.00", "0", "Active"],
        ["2", "10/11/2025", "INVENTED STEEL", "Listed Equity Share", "Market", "Market", "Long term", "4.00", "500.00", "2,000", "900.00", "250.00", "1,000.00", "0", "Active"],
        ["3", "10/11/2025", "INVENTED PORTS", "Listed Equity Share", "Market", "Market", "Short term", "3.00", "1,000.00", "3,000", "3,100.00", "0", "0", "0", "Active"])
EXPECTED = {("SFT-17-LES(M) 2025-11-10 long 1", "price"): 1000, ("SFT-17-LES(M) 2025-11-10 long 1", "cost"): 700, ("SFT-17-LES(M) 2025-11-10 long 1", "value_2018"): 600,
            ("SFT-17-LES(M) 2025-11-10 long 2", "price"): 2000, ("SFT-17-LES(M) 2025-11-10 long 2", "cost"): 900, ("SFT-17-LES(M) 2025-11-10 long 2", "value_2018"): 1000,
            ("SFT-17-LES(M) 2025-11-10 short", "price"): 3000, ("SFT-17-LES(M) 2025-11-10 short", "cost"): 3100}


def test_sales_with_joined_cells_and_no_headings():
    joined = (["1 10/11/2025", "INVENTED MOTORS Listed", "Equity Share Market Market", "Long term 2.00", "500.00 1,000", "700.40", "300.00 600.00", "0 Active"],
              [" ".join(SOLD[1])], [*SOLD[2][:11], "0", "VALUE 0", "0 Active"])
    for rows in (SOLD, joined):
        extract = ais.read(reading(SHARES, *rows))
        assert sales(extract) == EXPECTED and all(c.passed for c in extract.checks)


def test_one_lost_sale_does_not_shift_the_others():
    found, _ = compare({"pdfplumber": ais.read(reading(SHARES, *SOLD)), "docling": ais.read(reading(SHARES, *SOLD[1:]))})
    assert {c.found.group for c in found if c.found.field.startswith("sale_") and c.status == "check"} == {"SFT-17-LES(M) 2025-11-10 long 1"}


def test_a_fund_sale_has_the_tax_on_it_before_the_cost():
    fund = ["1", "Invented Fund(1)", "04/03/2026", "Unit of Equity Oriented Mutual Fund", "Invented Small Cap", "AMC (redemption )", "AMC (purchase)", "Short term",
            "21.12", "247.70", "5,232", "0.05", "5,000.06", "0", "0", "0", "Active"]
    extract = ais.read(reading(["5", "SFT-18-EMF(M)", "Sale of unit of equity oriented mutual fund", "INVENTED REGISTRAR", "1", "5,232.00"], fund))
    assert sales(extract) == {("SFT-18-EMF(M) 2026-03-04 short", "price"): 5232, ("SFT-18-EMF(M) 2026-03-04 short", "cost"): 5000}


def test_a_sale_whose_figures_do_not_fit_is_not_read():
    wrong = [*SOLD[0][:9], "9,000", *SOLD[0][10:]]
    assert not sales(ais.read(reading(SHARES, wrong)))


@pytest.mark.parametrize("kind", ["Unlisted Equity Share", "Other Units", "Debenture"])
def test_other_kinds_are_not_taken_for_listed_shares(kind):
    assert not sales(ais.read(reading(SHARES, [*SOLD[0][:3], kind, *SOLD[0][4:]])))


def test_the_same_number_in_two_sections_stays_two_shares():
    """The value of 2018 is compared share by share, so two shares must not be added up."""
    extract = ais.read(reading(SHARES, SOLD[0], ["6", *SHARES[1:]], SOLD[0]))
    assert [f.value for f in extract.found if f.field == "sale_price"] == [1000, 1000]


def test_summary_that_ran_into_the_headings_keeps_its_sales_apart():
    extract = ais.read(reading(SHARES, *SOLD, ["SR. NO.", "SFT-17-EMF(M) DATE OF SALE", "STATUS"], [*SOLD[2][:3], "Unit of Equity Oriented Mutual Fund", *SOLD[2][4:]]))
    assert sales(extract) == EXPECTED | {("SFT-17-EMF(M) 2025-11-10 short", "price"): 3000, ("SFT-17-EMF(M) 2025-11-10 short", "cost"): 3100}
    assert all(c.passed for c in extract.checks)


@pytest.mark.parametrize("rows", [
    (["12", "TDS-194LBA", "Income from units of a business trust", "", "4 28"],),
    (["12 TDS-194LBA Income from units of a business trust INVENTED TRUST 4 28"],),
    (["12", "TDS-194LBA", "Income from units of a business trust", "INVENTED TRUST", "4", ""], ["", "(AAACT5555P)", "", "", "", "28"])], ids=["joined", "one cell", "slipped"])
def test_the_amount_of_a_summary_row(rows):
    assert [(f.field, f.value) for f in ais.read(reading(*rows)).found] == [("TDS-194LBA", 28)]


def test_a_failed_sum_is_not_hidden_by_one_that_held():
    """Two sections with one name: the second does not add up, for either reader."""
    both = Extract([Found("sale_price", "Sold", 100, group="A 1")], [Check("Sales add up", True, ("sale_price",), "A"), Check("Sales add up", False, ("sale_price",), "A")])
    found, checks = compare({"pdfplumber": both, "docling": both})
    assert [c.passed for c in checks] == [False] and found[0].status == "check"


def test_a_sum_follows_its_figure_to_the_right_name():
    def one(label, group, passed):
        return Extract([Found("TDS-192", label, 500, group=group)], [Check(f"Entries of {label} add up", passed, ("TDS-192",), group)])
    found, checks = compare({"pdfplumber": one("Salary", "INVENTED LIMITED", True), "docling": one("Sal ary", "12 500", False)})
    assert [c.passed for c in checks] == [True] and [c.status for c in found] == ["agreed"]


@pytest.mark.parametrize("degrees", [90, 180, 270])
def test_a_scan_on_its_side_is_turned(degrees):
    pages = pypdfium2.PdfDocument(d.form16())
    images = [pages[i].render(scale=2.5).to_pil().convert("RGB").rotate(degrees, expand=True) for i in range(len(pages))]
    out = io.BytesIO()
    images[0].save(out, "PDF", save_all=True, append_images=images[1:], resolution=180)
    timeline = Fake(add=lambda *a, **k: None, keep=lambda *a, **k: None)
    kind, turned = pipeline._upright(out.getvalue(), "", docling_reader.read(out.getvalue(), "", True), timeline)
    got = {f.field: f.value for f in form16.read(turned).found}
    assert kind == "form16" and (got["gross_salary"], got["tds"], got["d80c"]) == (1500000, 132000, 165000)
