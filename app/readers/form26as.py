"""Form 26AS, as the portal's text file (cells split by ^) or as a PDF."""
import re
from collections import defaultdict

from ..reading.rows import Reading, Row, amounts, clean, day
from .found import Check, Extract, Found

PAN, TAN = re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b"), re.compile(r"\b[A-Z]{4}\d{5}[A-Z]\b")
SECTION = re.compile(r"^(19[2-6]\w{0,4}|206\w{1,4})$")
BOOKED = {"F": "", "O": "over-booked", "U": "not matched with a payment by the deductor", "P": "provisional"}


def recognises(text: str) -> bool:
    return "^PART-I" in text or bool(re.search(r"annual tax statement|form\s*(no\.?)?\s*26\s*as", text, re.I))


def from_text(data: str) -> Reading:
    rows = [Row(1, [clean(c) for c in line.split("^")]) for line in data.splitlines() if line.strip("^ \r\n")]
    return Reading("text file", rows, [], 1)


def pan(reading: Reading) -> str | None:
    for i, row in enumerate(reading.rows):
        for column, cell in enumerate(row.cells):
            if "Permanent Account Number" in cell:
                for r in (row, *reading.rows[i + 1:i + 2]):
                    if match := PAN.search(r.text):
                        return match[0]
    match = re.search(r"Permanent Account Number[^A-Z]*\(?PAN\)?\W*([A-Z]{5}\d{4}[A-Z])\b", reading.text)
    return match[1] if match else None


def year(text: str) -> str | None:
    if match := re.search(r"assessment\s+year\W{0,20}(20\d\d-\d\d)\b", text, re.I):
        return match[1]
    years = re.search(r"\b(20\d\d-\d\d)\s+(20\d\d-\d\d)\b", text)  # text file: financial year, then assessment year
    return years[2] if years else None


def read(reading: Reading) -> Extract:
    part, deductor = "I", ""
    entries: dict[tuple[str, str, str], list] = defaultdict(list)  # (I or VI, deductor, section) -> (row, paid, tax, status)
    totals: dict[tuple[str, str], list[int]] = defaultdict(lambda: [0, 0])  # paid, tax
    for row in reading.rows:
        if heading := re.search(r"PART\s*-?\s*(X|IX|IV|V?I{1,3}|V)\b", row.text):
            part = heading[1]
            if not TAN.search(row.text):
                continue
        values = amounts(Row(row.page, [c for c in row.cells if not re.fullmatch(r"\d{1,4}", c)]))  # not the serial number
        section = next((c for c in row.cells if SECTION.match(c)), None)
        if part not in ("I", "VI") or len(values) < 3:
            continue
        if tan := TAN.search(row.text):
            deductor = tan[0]
            totals[part, deductor][0] += values[-3]
            totals[part, deductor][1] += values[-2]
        elif section and any(day(c) for c in row.cells):
            status = next((c for c in row.cells if c in BOOKED), "F")
            entries[part, deductor, section].append((row, values[-3], values[-2], status))
    found, checks = [], []
    for (part, tan, section), rows in entries.items():
        counted = [x for x in rows if x[3] == "F"]
        others = sum(x[2] for x in rows if x[3] != "F")
        note = f"Rs {others} more is {BOOKED[next(x[3] for x in rows if x[3] != 'F')]} and was left out" if others else ""
        what, tax = ("Collected", "tcs") if part == "VI" else ("Deducted", "tds")
        row, group = rows[0][0], f"{tan} {section}"
        found.append(Found(f"paid_{tax}", f"Amount paid, s.{section}", sum(x[1] for x in counted), row.page, row.text, group, note=note))
        found.append(Found(tax, f"{what} u/s {section}", sum(x[2] for x in counted), row.page, row.text, group, note=note))
    for (part, tan), total in totals.items():
        mine = [x for (p, d, _), rows in entries.items() if (p, d) == (part, tan) for x in rows]
        right = abs(sum(x[1] for x in mine) - total[0]) <= 2 and abs(sum(x[2] for x in mine) - total[1]) <= 2
        checks.append(Check(f"Entries of {tan} add up to its totals", right, ("paid_tds", "tds", "paid_tcs", "tcs"), tan))
    return Extract(found, checks)
