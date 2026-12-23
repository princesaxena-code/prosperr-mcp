"""Annual Information Statement (PDF). Its summary rows give a code, a source and an amount; the rows below them give the details."""
import re

from ..reading.rows import Reading, Row, amount, amounts, day
from .found import Check, Extract, Found

PAN = re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b")
CODE = re.compile(r"\b(TDS|TCS|SFT)\s?-\s?(\d{2,3}[A-Z]{0,3})((?:-[A-Z]{3})?)\s?(\([A-Za-z]{1,4}\))?", re.I)
LABELS = {"SFT-016(SB)": "Savings interest", "SFT-016(TD)": "Fixed deposit interest", "SFT-016(RD)": "Recurring deposit interest",
          "SFT-016(OTHERS)": "Other interest", "SFT-015": "Dividend", "TDS-192": "Salary", "TDS-194A": "Interest with TDS", "TDS-194": "Dividend with TDS",
          "TDS-194K": "Fund income with TDS"}
SALE = re.compile(r"^SFT-(17|18|017|018)(?!.*PUR)", re.I)
ADVANCE, SELF = re.compile(r"advance tax|\(?\b0?100\b\)?", re.I), re.compile(r"self[- ]assessment|\(?\b0?300\b\)?", re.I)


def recognises(text: str) -> bool:
    return "annual information statement" in text.lower()


def pan(reading: Reading) -> str | None:
    match = PAN.search(" ".join(r.text for r in (*reading.lines, *reading.rows) if r.page == 1))
    return match[0] if match else None


def code_in(row: Row) -> str | None:
    match = next((m for c in row.cells if (m := CODE.search(c))), None)
    return f"{match[1]}-{match[2]}{match[3] or ''}{(match[4] or '')}".upper().replace(" ", "") if match else None


def _is_summary(row: Row) -> bool:
    return len(row.cells) >= 4 and code_in(row) is not None and bool(amounts(row))


def read(reading: Reading) -> Extract:
    found: dict[tuple, Found] = {}
    checks: list[Check] = []
    detail_columns: list[int] | None = None
    current: Found | None = None
    details, any_details = 0, False

    def finish() -> None:
        if current and any_details:
            checks.append(Check(f"Entries of {current.label} add up", abs(details - int(current.value)) <= 2, (current.field,), current.group))

    for row in reading.rows:
        heads = [c.upper() for c in row.cells]
        if _is_summary(row):
            finish()
            code, value = code_in(row), amounts(row)[-1]
            at = next(i for i, c in enumerate(row.cells) if CODE.search(c))
            texts = [c for c in row.cells[at + 1:] if c and amount(c) is None]
            source = texts[-1] if len(texts) > 1 else ""
            source = PAN.sub("", source).replace("()", "").strip(" .")[:60]
            label = LABELS.get(code) or (f"Sale: {texts[0]}" if SALE.match(code) and texts else texts[0] if texts else code)
            current = Found(code, label[:80], value, row.page, row.text, source)
            if current.key in found:  # the same bank twice: add up
                current = current._replace(value=int(found[current.key].value) + value)
            found[current.key] = current
            details, any_details, detail_columns, own = 0, False, None, value
            current = current._replace(value=own)
        elif any("STATUS" == h for h in heads) and any("AMOUNT" in h or "CONSIDERATION" in h for h in heads):
            wanted = [i for i, h in enumerate(heads) if re.search(r"AMOUNT PAID|CONSIDERATION|DIVIDEND AMOUNT|INTEREST AMOUNT|^AMOUNT$|AMOUNT PAID/CREDITED", h)]
            detail_columns = [wanted[0], heads.index("STATUS")] if wanted else None
        elif current and detail_columns and max(detail_columns) < len(row.cells) and row.cells[detail_columns[1]].lower() == "active":
            if (value := amount(row.cells[detail_columns[0]])) is not None:
                details, any_details = details + value, True
        elif paid := _tax_paid(row):
            found[paid.key] = paid
    finish()
    return Extract(list(found.values()), checks)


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
    """Part B3. Columns: year, major head, minor head, tax, surcharge, cess, others, total, BSR code, date, challan, CIN."""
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
    return Found(field, f"{name} paid on {when:%d %b %Y}", total, row.page, row.text, when.isoformat())
