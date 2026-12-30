"""Form 26AS, as the portal's text file (cells split by ^) or as a PDF."""
import re
from collections import defaultdict

from ..reading.rows import Reading, Row, amounts, clean, day
from .found import Check, Extract, Found

PAN, TAN = re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b"), re.compile(r"\b[A-Z]{4}\d{5}[A-Z]\b")
SECTION = re.compile(r"^(19[2-6]\w{0,4}|206\w{1,4})\s?(\(\w{1,3}\))*$")  # 194A, 194I(b)
PART = re.compile(r"PART\s*-?\s*(X|IX|IV|V?I{1,3}|V)\b")
ACKNOWLEDGEMENT = re.compile(r"\b[A-Z]{1,3}\d{6,}\b")  # of the buyer's or tenant's own form
OTHER_TABLE = re.compile(r"Sr\. ?No.*(Acknowledgement|Certificate Number|Challan Details|Refund Issued|Short Payment)", re.I)
BOOKED = {"F": "", "O": "over-booked", "U": "not matched with a payment by the deductor", "P": "provisional"}


def recognises(text: str) -> bool:
    return "^PART-I" in text or bool(re.search(r"annual tax statement|form\s*(no\.?)?\s*26\s*as", text, re.I))


def from_text(data: str) -> Reading:
    rows = [Row(1, [clean(c) for c in line.split("^")]) for line in data.splitlines() if line.strip("^ \r\n")]
    return Reading("text file", rows, [], 1)


def pan(reading: Reading) -> str | None:
    for i, row in enumerate(reading.rows):
        for cell in row.cells:
            if "Permanent Account Number" in cell:
                for r in (row, *reading.rows[i + 1:i + 2]):
                    if match := PAN.search(r.text):
                        return match[0]
    match = re.search(r"Permanent Account Number[^A-Z]*\(?PAN\)?\W*([A-Z]{5}\d{4}[A-Z])\b", reading.text)
    return match[1] if match else None


def _part_by_columns(text: str) -> str | None:
    """In the PDF the part headings are outside the tables, so the column names tell what a table is."""
    if re.search(r"TAN of Collector", text, re.I):
        return "VI"
    if re.search(r"TAN of Deductor", text, re.I):
        return "I"
    if re.search(r"PAN of Deductor", text, re.I):
        return "IV"
    if re.search(r"TDS Certificate Number", text, re.I) and not re.search(r"other than TDS", text, re.I):
        return None  # the second heading of the same table
    return "other" if OTHER_TABLE.search(text) else None


def _add(total: list[int], amounts: tuple[int, int]) -> None:
    total[0] += amounts[0]
    total[1] += amounts[1]


def _from_buyers(rows: list[Row]) -> Extract:
    """Part IV: tax deducted by someone without a TAN, such as the buyer of a house (194IA) or a tenant (194IB). One row for the deal, then one for each payment of tax."""
    deals: list[tuple[Row, str, list[int], list[tuple[str, int, str]]]] = []  # row, acknowledgement, [paid, tax], [(section, tax, status)]
    for row in rows:
        values = amounts(Row(row.page, [c for c in row.cells if not re.fullmatch(r"\d{1,4}", c)]))
        section = next((c.replace(" ", "") for c in row.cells if SECTION.match(c)), None)
        if section and values and deals:
            deals[-1][3].append((section, values[-1], next((c for c in row.cells if c in BOOKED), "F")))
        elif len(values) >= 2 and (number := ACKNOWLEDGEMENT.search(row.text)):
            deals.append((row, number[0], values[-2:], []))
    found, checks = [], []
    for row, number, (paid, tax), payments in deals:
        group = f"{number} {payments[0][0] if payments else 'unknown'}"
        others = [p for p in payments if p[2] != "F"]
        note = f"Rs {sum(p[1] for p in others)} more is {BOOKED[others[0][2]]} and was left out" if others else ""
        found.append(Found("paid_tds", f"Amount paid, s.{group.split()[1]}", paid, row.page, row.text, group, note=note))
        found.append(Found("tds", f"Deducted u/s {group.split()[1]}", sum(p[1] for p in payments if p[2] == "F"), row.page, row.text, group, note=note))
        checks.append(Check(f"Payments of {number} add up to its total", abs(sum(p[1] for p in payments) - tax) <= 2, ("paid_tds", "tds"), group))
    return Extract(found, checks)


def read(reading: Reading) -> Extract:
    part, deductor, own = "I", "", (0, 0)
    headed = any(PART.search(r.text) for r in reading.rows)
    entries: dict[tuple[str, str, str], list] = defaultdict(list)  # (I or VI, deductor, section) -> (row, paid, tax, status)
    from_buyers: list[Row] = []
    totals: dict[tuple[str, str], list[int]] = defaultdict(lambda: [0, 0])  # paid, tax
    for row in reading.rows:
        if not headed and (named := _part_by_columns(row.text)):
            part = named
            continue
        if heading := PART.search(row.text):
            part = heading[1]
            if not TAN.search(row.text):
                continue
        if part == "IV":
            from_buyers.append(row)
            continue
        values = amounts(Row(row.page, [c for c in row.cells if not re.fullmatch(r"\d{1,4}", c)]))  # not the serial number
        section = next((c for c in row.cells if SECTION.match(c)), None)
        if part not in ("I", "VI") or len(values) < 3:
            continue
        if tan := TAN.search(row.text):
            deductor, own = tan[0], (values[-3], values[-2])
            _add(totals[part, deductor], own)
        elif section and any(day(c) for c in row.cells):
            section = section.replace(" ", "")
            if part == "I" and section.startswith("206C"):  # tax collected, under a heading the reader lost
                _add(totals["I", deductor], (-own[0], -own[1]))
                part = "VI"
                _add(totals[part, deductor], own)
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
        if total == [0, 0] and not any((p, d) == (part, tan) for p, d, _ in entries):
            continue  # moved to tax collected
        mine = [x for (p, d, _), rows in entries.items() if (p, d) == (part, tan) for x in rows]
        right = abs(sum(x[1] for x in mine) - total[0]) <= 2 and abs(sum(x[2] for x in mine) - total[1]) <= 2
        checks.append(Check(f"Entries of {tan} add up to its totals", right, ("paid_tds", "tds", "paid_tcs", "tcs"), tan))
    buyers = _from_buyers(from_buyers)
    return Extract(found + buyers.found, checks + buyers.checks)
