"""Annual Information Statement (PDF). Its summary rows give a code, a source and an amount; the rows below them give the details."""
import re

from ..engine import current_year
from ..reading.rows import Reading, Row, amount, amounts, day
from .ais_sales import SALE, Sales
from .found import Check, Extract, Found
from .years import YEAR

PAN = re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b")
CODE = re.compile(r"\b(TDS|TCS|SFT|EXC)\s?-\s?(\d{2,3}[A-Z]{0,3}|Ann\.II-(?:SAL|HRA)|GSTR\d[A-Z]?)((?:-[A-Z]{3})?)\s?(\([A-Za-z]{1,4}\))?", re.I)
UNKNOWN_CODE = re.compile(r"[A-Z]{3}-[A-Z][\w.()-]*(?=\s|$)")  # a kind of line not met before: shown under its own name, never mixed into the line above it
LABELS = {"SFT-016(SB)": "Savings interest", "SFT-016(TD)": "Fixed deposit interest", "SFT-016(RD)": "Recurring deposit interest",
          "SFT-016(OTHERS)": "Other interest", "SFT-015": "Dividend", "TDS-192": "Salary", "TDS-ANN.II-SAL": "Salary, employer's yearly statement", "TDS-194A": "Interest with TDS", "TDS-194": "Dividend with TDS",
          "TDS-194K": "Fund income with TDS", "TDS-ANN.II-HRA": "Rent a tenant told their employer about", "EXC-GSTR1": "Sales in GST return 1",
          "EXC-GSTR3B": "Sales in GST return 3B", "EXC-GSTR1(P)": "Purchases in sellers' GST returns"}
COUNT_AND_AMOUNT = re.compile(r"(?:^|\s)\d{1,5}\s+([\d,]+(?:\.\d{1,2})?)$")  # what a summary row ends with
NUMBERS = re.compile(r"[\d,. ]+")
ADVANCE, SELF = re.compile(r"advance tax|\(?\b0?100\b\)?", re.I), re.compile(r"self[- ]assessment|\(?\b0?300\b\)?", re.I)


def recognises(text: str) -> bool:
    return "annual information statement" in text.lower()


def pan(reading: Reading) -> str | None:
    match = PAN.search(" ".join(r.text for r in (*reading.lines, *reading.rows) if r.page == 1))
    return match[0] if match else None


def code_in(row: Row) -> str | None:
    match = next((m for c in row.cells if (m := CODE.search(c))), None)
    if match:
        return f"{match[1]}-{match[2]}{match[3] or ''}{(match[4] or '')}".upper().replace(" ", "")
    is_detail = any(c.lower() in ("active", "inactive") for c in row.cells)  # a tenant's or a share's name can look like a code
    if len(row.cells) > 1 and row.cells[0].isdigit() and not is_detail and (new := UNKNOWN_CODE.match(row.cells[1])):
        return new[0].upper()
    return None


def _is_summary(row: Row) -> bool:
    return code_in(row) is not None and (len(row.cells) >= 4 and bool(amounts(row)) or bool(COUNT_AND_AMOUNT.search(row.text)))


def _stated(row: Row, below: Row | None) -> int:
    """The amount of a summary row. Its cells can be joined, and the amount can slip into the row below."""
    if match := COUNT_AND_AMOUNT.search(row.text):
        return amount(match[1])
    slipped = amounts(below) if below and not below.cells[0] and code_in(below) is None else []
    return slipped[0] if len(slipped) == 1 else amounts(row)[-1]


def read(reading: Reading) -> Extract:
    found: dict[tuple, Found] = {}
    checks: list[Check] = []
    detail_columns: list[int] | None = None
    current: Found | None = None
    details, entries = 0, 0
    sales = Sales()

    def finish() -> None:
        if current and entries:
            checks.append(Check(f"Entries of {current.label} add up", abs(details - int(current.value)) <= max(2, entries // 2), (current.field,), current.group))

    for row, below in zip(reading.rows, [*reading.rows[1:], None]):
        heads = [re.sub(r"\bSTATU\s?S\b", "STATUS", c.upper()) for c in row.cells]  # a narrow column breaks the word
        if _is_summary(row):
            finish()
            code, value = code_in(row), _stated(row, below)
            sales.section(code, value, row.cells[0])
            at = next((i for i, c in enumerate(row.cells) if CODE.search(c)), 1)
            texts = [c for c in row.cells[at + 1:] if c and not NUMBERS.fullmatch(c)]
            source = texts[-1] if len(texts) > 1 else ""
            source = PAN.sub("", source).replace("()", "").strip(" .")[:60] or f"unnamed, row {row.cells[0] or len(found) + 1}"  # two rows without a name are not one bank
            label = LABELS.get(code) or (f"Sale: {texts[0]}" if SALE.match(code) and texts else texts[0] if texts else code)
            current = Found(code, label[:80], value, row.page, row.text, source)
            if current.key in found:  # the same bank twice: add up
                current = current._replace(value=int(found[current.key].value) + value)
            found[current.key] = current
            details, entries, detail_columns, own = 0, 0, None, value
            current = current._replace(value=own)
        elif any("STATUS" == h for h in heads) and SALE.match(code_in(row) or ""):  # the summary row ran into the headings below it
            finish()
            current, details, entries, detail_columns = None, 0, 0, None
            sales.section(code_in(row), None)
            sales.heading(row)
        elif sales.heading(row) or sales.add(row):
            detail_columns = None
        elif not sales.rows and any("STATUS" == h for h in heads) and any("AMOUNT" in h or "CONSIDERATION" in h or h in ("GROSS SALARY", "RENT/HRA CLAIMED", "PURCHASE FROM SUPPLIER") for h in heads):
            wanted = [i for i, h in enumerate(heads) if re.search(r"GROSS AMOUNT RECEIVED|^AMOUNT PAID|CONSIDERATION|DIVIDEND AMOUNT|INTEREST AMOUNT|^AMOUNT$|^GROSS SALARY$|^RENT/HRA CLAIMED$|^PURCHASE FROM SUPPLIER$|AMOUNT PAID/CREDITED", h)]
            detail_columns = [wanted[0], heads.index("STATUS")] if wanted else None
        elif current and detail_columns and max(detail_columns) < len(row.cells) and row.cells[detail_columns[1]].lower() == "active":
            if (value := amount(row.cells[detail_columns[0]])) is not None:
                details, entries = details + value, entries + 1
        elif paid := _tax_paid(row):
            before = found.get(paid.key)  # two payments on one day
            found[paid.key] = paid._replace(value=int(before.value) + int(paid.value)) if before else paid
    finish()
    sales.finish()
    return Extract([*found.values(), *sales.found()], checks + sales.checks)


def read_file(reading: Reading, summaries: int, changed: bool) -> Extract:
    """The portal's data file. If a section was not understood, or feedback changed an amount, every figure goes to the user."""
    found, checks = read(reading)
    understood = sum(_is_summary(r) for r in reading.rows if r.page == 2)
    fields = tuple({f.field for f in found})
    checks.append(Check(f"All {summaries} sections of the file were understood", understood == summaries, fields))
    if changed:
        checks.append(Check("The amounts reported are also the ones accepted in AIS feedback", False, fields))
    return Extract(found, checks)


def _tax_paid(row: Row) -> Found | None:
    """Part B3. Columns: year, major head, minor head, tax, surcharge, cess, others, total, BSR code, date, challan, CIN.
    It lists what was paid during the year, so tax paid late for an earlier year is in it too."""
    when = next((day(c) for c in row.cells if day(c)), None)
    minor = " ".join(row.cells[2:5])
    field = "advance_tax" if ADVANCE.search(minor) else "self_assessment_tax" if SELF.search(minor) else None
    if not when or not field or len(row.cells) < 8:
        return None
    before = row.cells[:next(i for i, c in enumerate(row.cells) if day(c))]
    values = [v for c in before[4:] if (v := amount(c)) is not None]
    if len(values) < 2:
        return None
    # The BSR code is the last number before the date and the total the one before it; the parts must add up to the total.
    total = next((v for i, v in enumerate(values) if i and v == sum(values[:i])), max(values[:-1]))
    name = "Advance tax" if field == "advance_tax" else "Self-assessment tax"
    year = next((f"{y[1]}-{y[2]}" for c in row.cells[:4] if (y := re.fullmatch(YEAR, c.strip()))), None)
    if year and year != current_year():
        return Found("tax_of_other_year", f"{name} for {year}, paid on {when:%d %b %Y}", total, row.page, row.text, f"{year} {when.isoformat()}")
    return Found(field, f"{name} paid on {when:%d %b %Y}", total, row.page, row.text, when.isoformat(), note="" if year else "The year this tax is for could not be read")
