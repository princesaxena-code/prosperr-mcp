"""Form 16: Part A (tax deducted, by quarter) and Part B (salary, exemptions and deductions), in the layout TRACES gives."""
import re

from ..reading.rows import Reading, Row, amounts, money
from .found import Check, Extract, Found

# field, label, what the row says, which amount in the row. Chapter VI-A rows show the amount paid first and the amount allowed after it.
LAST, FIRST = -1, 0
FIELDS = [
    ("salary_17_1", "Salary u/s 17(1)", r"salary as per provisions.*17\(1\)", LAST),
    ("perquisites_17_2", "Perquisites u/s 17(2)", r"value of perquisites.*17\(2\)", LAST),
    ("profits_17_3", "Profits in lieu of salary u/s 17(3)", r"profits? in lieu.*17\(3\)", LAST),
    ("gross_salary", "Gross salary", r"^\W*\(?d\)?\W*total\b(?!.*(deduction|80c|exempt))|^\W*\([a-z]\)\W*total\W*[\d,. ]+$", LAST),
    ("other_employer_salary", "Salary from other employers", r"reported total amount of salary received from other employer", LAST),
    ("exempt_travel", "Travel concession, s.10(5)", r"travel concession.*10\(5\)", LAST),
    ("exempt_gratuity", "Gratuity, s.10(10)", r"gratuity.*10\(10\)", LAST),
    ("exempt_pension", "Commuted pension, s.10(10A)", r"commuted value of pension.*10\(10a\)", LAST),
    ("exempt_leave", "Leave encashment, s.10(10AA)", r"leave salary encashment.*10\(10aa\)", LAST),
    ("exempt_hra", "House rent allowance, s.10(13A)", r"house rent allowance.*10\(13a\)", LAST),
    ("exempt_special", "Special allowances, s.10(14)", r"other special allowances?.*10\(14\)", LAST),
    ("exempt_other", "Other exemptions u/s 10", r"\(?h\)?\W*total amount of any other exemption", LAST),
    ("exempt_total", "Total exemptions u/s 10", r"total amount of exemption claimed under section 10", LAST),
    ("standard_deduction", "Standard deduction", r"standard deduction.*16\(ia\)", LAST),
    ("entertainment", "Entertainment allowance", r"entertainment allowance.*16\(ii\)", LAST),
    ("professional_tax", "Professional tax", r"tax on employment.*16\(iii\)", LAST),
    ("income_from_salary", "Income chargeable under Salaries", r"income chargeable under the head\W*salar", LAST),
    ("house_property", "House property income told to the employer", r"income \(?or admissible loss\)? from house property", LAST),
    ("other_sources", "Other income told to the employer", r"income under the head other sources", LAST),
    ("d80c", "80C", r"deduction in respect of life insurance premia.*80c\b", FIRST),
    ("d80ccc", "80CCC", r"contribution to certain pension funds.*80ccc\b", FIRST),
    ("d80ccd1", "Own NPS, 80CCD(1)", r"contribution by taxpayer to (notified )?pension scheme.*80ccd ?\(1\)(?!b)", FIRST),
    ("d80ccd1b", "Extra own NPS, 80CCD(1B)", r"80ccd ?\(1b\)", FIRST),
    ("d80ccd2", "Employer NPS, 80CCD(2)", r"contribution by employer.*80ccd ?\(2\)", FIRST),
    ("d80d", "Health insurance, 80D", r"health insurance premia.*80d\b", FIRST),
    ("d80e", "Education loan interest, 80E", r"interest on loan taken for higher education.*80e\b", FIRST),
    ("d80g", "Donations, 80G", r"donations to certain funds.*80g\b", FIRST),
    ("d80tta", "Savings interest, 80TTA", r"interest on deposits in savings account.*80tta\b", FIRST),
]
PATTERNS = [(f, label, re.compile(p, re.I), which) for f, label, p, which in FIELDS]
PAN, TAN = re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b"), re.compile(r"\b[A-Z]{4}\d{5}[A-Z]\b")
GAP = re.compile(r"(?<=\d)\s+(?=\()")  # some forms print "section 10 (10AA)", others "section 10(10AA)"
ALWAYS = ("salary_17_1", "gross_salary")


def recognises(text: str) -> bool:
    return bool(re.search(r"form\s*no\.?\s*16\b(?!\s*a\b)", text, re.I)) and "section 203" in text.lower()


def employer(text: str) -> str:
    found = TAN.search(text)
    return found[0] if found else ""


def pan(reading: Reading) -> str | None:
    """The employee's PAN, from the column headed so. Otherwise the only one that belongs to an individual."""
    for i, row in enumerate(reading.rows):
        for column, cell in enumerate(row.cells):
            if re.search(r"PAN of the Employee", cell, re.I):
                below = [cell, *(r.cells[column] for r in reading.rows[i + 1:i + 3] if column < len(r.cells))]
                if match := PAN.search(" ".join(below)):
                    return match[0]
    people = {p for p in PAN.findall(reading.text) if p[3] == "P"}
    return people.pop() if len(people) == 1 else None


def read(reading: Reading) -> Extract:
    group = employer(reading.text)
    found: dict[str, Found] = {}
    for row in (*reading.rows, *reading.lines):  # tables first: a label that wraps stays in one cell there
        values = amounts(row)
        if not values:
            continue
        text = GAP.sub("", row.text)
        for field, label, pattern, which in PATTERNS:
            if field not in found and pattern.search(text):
                found[field] = Found(field, label, values[which], row.page, row.text, group)
                break
    quarters, total = _tax_deducted(reading)
    checks = []
    if total:
        found["tds"] = Found("tds", "Tax deducted from salary", total[1], total[0].page, total[0].text, group)
        checks.append(Check("Quarters add up to the tax deducted", sum(q[1] for q in quarters) == total[1], ("tds",), group))

    def value(field: str) -> int:
        return int(found[field].value) if field in found else 0
    if "gross_salary" in found:
        parts = value("salary_17_1") + value("perquisites_17_2") + value("profits_17_3")
        checks.append(Check("17(1) + 17(2) + 17(3) = gross salary", abs(parts - value("gross_salary")) <= 2,
                            ("salary_17_1", "perquisites_17_2", "profits_17_3", "gross_salary"), group))
    if "income_from_salary" in found and "gross_salary" in found:
        parts = value("gross_salary") + value("other_employer_salary") - value("exempt_total") - value("standard_deduction") \
            - value("entertainment") - value("professional_tax")
        checks.append(Check("Gross salary less exemptions and deductions = income from salary", abs(parts - value("income_from_salary")) <= 3,
                            ("gross_salary", "exempt_total", "standard_deduction", "professional_tax", "income_from_salary"), group))
    exempt = [k for k in found if k.startswith("exempt_") and k != "exempt_total"]
    if "exempt_total" in found:
        checks.append(Check("Exemptions add up to their total", abs(sum(map(value, exempt)) - value("exempt_total")) <= 3, (*exempt, "exempt_total"), group))
    return Extract([f for f in found.values() if f.value or f.field in ALWAYS], checks)


def _tax_deducted(reading: Reading) -> tuple[list, tuple[Row, int] | None]:
    """Part A: (row, tax deducted) for each quarter and for the total. Columns: amount paid, tax deducted, tax deposited."""
    for source in (reading.rows, reading.lines):
        quarters, total, paid = [], None, 0
        for row in source:
            text, values = row.text, max(amounts(row), money(row.text), key=len)  # words of the next line can end up in the same cell
            if len(values) < 3 and not (len(values) == 2 and values[0] == values[1]):  # a scan can spoil a cell: deducted = deposited still tells
                continue
            if re.match(r"^\W*Q[1-4Il]\b", text):  # a scan can give QI for Q1
                quarters.append((row, values[-2]))
                paid += values[0]
            elif len(quarters) > 1 and not total and values[0] == paid and values[-2] == sum(q[1] for q in quarters):
                total = (row, values[-2])  # a scan can lose the word Total: both sums tell
            elif re.match(r"^\W*total\W*(\(?rs\.?\)?)?", text, re.I) and quarters and not total:
                total = (row, values[-2])
        if total:
            return quarters, total
    return [], None
