"""Made-up documents in the layouts the portal and TRACES use, with known figures. Every person, PAN and TAN is invented."""
import io

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.pdfencrypt import StandardEncryption
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

PAN, TAN, TAN2 = "ABCPE1234F", "MUMA12345B", "DELB54321C"
NAME = "Asha Example"
STYLES = getSampleStyleSheet()
SMALL = STYLES["BodyText"].clone("small", fontSize=7, leading=8.5)


def money(n: int) -> str:
    s, out = str(abs(n)), ""
    s, out = s[:-3], s[-3:]
    while s:
        s, out = s[:-2], f"{s[-2:]},{out}"
    return f"{'-' if n < 0 else ''}{out}.00"


def _table(rows, widths, head=0):
    cells = [[Paragraph(str(c), SMALL) if len(str(c)) > 14 or i < head and " " in str(c) else str(c) for c in r] for i, r in enumerate(rows)]
    return Table(cells, colWidths=widths, style=TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, colors.black), ("FONTSIZE", (0, 0), (-1, -1), 7), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        *([("BACKGROUND", (0, 0), (-1, head - 1), colors.whitesmoke)] if head else [])]))


def _pdf(story, pagesize=A4, password="") -> bytes:
    out = io.BytesIO()
    SimpleDocTemplate(out, pagesize=pagesize, leftMargin=24, rightMargin=24, topMargin=24, bottomMargin=24,
                      encrypt=StandardEncryption(password, canPrint=1) if password else None).build(story)
    return out.getvalue()


def form16(salary=1450000, perquisites=50000, hra=180000, professional_tax=2500, d80c=(165000, 150000), d80d=25000, nps=60000, standard=50000,
           quarters=(30000, 30000, 30000, 42000), tan=TAN, wrong_total=0, year="2026-27", pan=PAN, leave=0, gap="") -> bytes:
    """`gap` goes between a section and its clause: some employers print "section 10 (10AA)"."""
    title, gross = STYLES["Heading4"], salary + perquisites
    exempt = hra + leave
    income = gross - exempt - standard - professional_tax
    allowed = d80c[1] + d80d + nps
    part_a = [
        Paragraph("FORM NO. 16", title), Paragraph("[See rule 31(1)(a)] PART A", SMALL),
        Paragraph("Certificate under Section 203 of the Income-tax Act, 1961 for tax deducted at source on salary paid to an employee under section 192", SMALL),
        Spacer(1, 6),
        _table([["Name and address of the Employer/Specified Bank", "Name and address of the Employee/Specified senior citizen"],
                ["INVENTED SOFTWARE PRIVATE LIMITED, 1 Test Road, Mumbai", f"{NAME}, 2 Sample Street, Pune"]], [270, 270], 1),
        _table([["PAN of the Deductor", "TAN of the Deductor", "PAN of the Employee", "Employee Reference No."], ["AAACI1111K", tan, pan, "E-77"]], [135] * 4, 1),
        _table([["CIT (TDS)", "Assessment Year", "Period with the Employer From", "To"], ["The Commissioner of Income Tax (TDS)", year, "01-Apr-2025", "31-Mar-2026"]],
               [135] * 4, 1),
        Spacer(1, 8), Paragraph("Summary of amount paid/credited and tax deducted at source thereon in respect of the employee", SMALL),
        _table([["Quarter(s)", "Receipt Numbers of original quarterly statements of TDS", "Amount paid/credited", "Amount of tax deducted (Rs.)",
                 "Amount of tax deposited / remitted (Rs.)"],
                *([f"Q{i}", f"QTAAAA{i}B", money(gross // 4), money(q), money(q)] for i, q in enumerate(quarters, 1)),
                ["Total (Rs.)", "", money(gross // 4 * 4), money(sum(quarters) + wrong_total), money(sum(quarters) + wrong_total)]], [70, 170, 100, 100, 100], 1),
        PageBreak()]
    w = [28, 322, 95, 95]
    part_b = [
        Paragraph("PART B (Annexure-I)", title), Paragraph("Details of Salary Paid and any other income and tax deducted", SMALL),
        _table([
            ["A", "Whether opting out of taxation u/s 115BAC(1A)?", "Yes", ""],
            ["1.", "Gross Salary", "Rs.", "Rs."],
            ["(a)", "Salary as per provisions contained in section 17(1)", money(salary), ""],
            ["(b)", "Value of perquisites under section 17(2) (as per Form No. 12BA, wherever applicable)", money(perquisites), ""],
            ["(c)", "Profits in lieu of salary under section 17(3) (as per Form No. 12BA, wherever applicable)", "0.00", ""],
            ["(d)", "Total", "", money(gross)],
            ["(e)", "Reported total amount of salary received from other employer(s)", "", "0.00"],
            ["2.", "Less: Allowances to the extent exempt under section 10", "", ""],
            ["(a)", "Travel concession or assistance under section 10(5)", "0.00", ""],
            ["(b)", "Death-cum-retirement gratuity under section 10(10)", "0.00", ""],
            ["(c)", "Commuted value of pension under section 10(10A)", "0.00", ""],
            ["(d)", f"Cash equivalent of leave salary encashment under section 10{gap}(10AA)", money(leave), ""],
            ["(e)", "House rent allowance under section 10(13A)", money(hra), ""],
            ["(f)", "Other special allowances under section 10(14)", "0.00", ""],
            ["(h)", "Total amount of any other exemption under section 10", "0.00", ""],
            ["(i)", "Total amount of exemption claimed under section 10 [2(a)+2(b)+2(c)+2(d)+2(e)+2(f)+2(h)]", "", money(exempt)],
            ["3.", "Total amount of salary received from current employer [1(d)-2(i)]", "", money(gross - exempt)],
            ["4.", "Less: Deductions under section 16", "", ""],
            ["(a)", "Standard deduction under section 16(ia)", money(standard), ""],
            ["(b)", "Entertainment allowance under section 16(ii)", "0.00", ""],
            ["(c)", "Tax on employment under section 16(iii)", money(professional_tax), ""],
            ["5.", "Total amount of deductions under section 16 [4(a)+4(b)+4(c)]", "", money(standard + professional_tax)],
            ["6.", 'Income chargeable under the head "Salaries" [(3+1(e)-5]', "", money(income)],
            ["7.", "Add: Any other income reported by the employee under as per section 192 (2B)", "", ""],
            ["(a)", "Income (or admissible loss) from house property reported by employee offered for TDS", "0.00", ""],
            ["(b)", "Income under the head Other Sources offered for TDS", "0.00", ""],
            ["9.", "Gross total income (6+8)", "", money(income)]], w),
        PageBreak(),
        _table([
            ["10.", "Deductions under Chapter VI-A", "Gross Amount", "Deductible Amount"],
            ["(a)", "Deduction in respect of life insurance premia, contributions to provident fund etc. under section 80C", *map(money, d80c)],
            ["(b)", "Deduction in respect of contribution to certain pension funds under section 80CCC", "0.00", "0.00"],
            ["(c)", "Deduction in respect of contribution by taxpayer to pension scheme under section 80CCD (1)", "0.00", "0.00"],
            ["(d)", "Total deduction under section 80C, 80CCC and 80CCD(1)", *map(money, d80c)],
            ["(e)", "Deductions in respect of amount paid/deposited to notified pension scheme under section 80CCD (1B)", "0.00", "0.00"],
            ["(f)", "Deduction in respect of contribution by Employer to pension scheme under section 80CCD (2)", money(nps), money(nps)],
            ["(g)", "Deduction in respect of health insurance premia under section 80D", money(d80d), money(d80d)],
            ["(h)", "Deduction in respect of interest on loan taken for higher education under section 80E", "0.00", "0.00"],
            ["11.", "Aggregate of deductible amount under Chapter VI-A", "", money(allowed)],
            ["12.", "Total taxable income (9-11)", "", money(income - allowed)]], w),
        Spacer(1, 10), Paragraph("Verification", title), Paragraph(f"I, Test Signatory, son/daughter of Test Parent, certify the above for {NAME}.", SMALL)]
    return _pdf(part_a + part_b)


ENTRIES = [(TAN, "192", [("30-Jun-2025", 375000, 30000, "F"), ("30-Sep-2025", 375000, 30000, "F"), ("31-Dec-2025", 375000, 30000, "F"), ("31-Mar-2026", 375000, 42000, "F")]),
           (TAN2, "194A", [("31-Mar-2026", 62000, 6200, "F")])]


# Part IV and Part VIII: acknowledgement, the other person's PAN, section, amount of the deal, [(day, tax, status)]
SOLD_HOUSE = ("AB12345678", "ZZZPZ9999Z", "194IA", 6000000, [("06-Nov-2025", 40000, "F"), ("08-Dec-2025", 20000, "F")])
BOUGHT_HOUSE = ("CD87654321", "YYYPY8888Y", "194IA", 5100000, [("27-Apr-2026", 51000, "F")])


def form26as_text(entries=ENTRIES, tcs=(), pan=PAN, year="2026-27", sold=(), bought=()) -> str:
    out = ["^Annual Tax Statement^", "",
           "File Creation Date^Permanent Account Number (PAN)^Current Status of PAN^Financial Year^Assessment Year^Name of Assessee^Address Line 1",
           f"20-Jul-2026^{pan}^Active^{int(year[:4]) - 1}-{year[:4]}^{year[:4]}-20{year[-2:]}^{NAME.upper()}^2 SAMPLE STREET", "", "^PART-I - Details of Tax Deducted at Source^"]

    def block(rows):
        for i, (tan, section, items) in enumerate(rows, 1):
            paid, tax = sum(x[1] for x in items), sum(x[2] for x in items)
            out.append("Sr. No.^Name of Deductor^TAN of Deductor^^^^^Total Amount Paid / Credited(Rs.)^Total Tax Deducted(Rs.)^Total TDS Deposited(Rs.)")
            out.append(f"{i}^INVENTED PAYER {i}^{tan}^^^^^{paid}.00^{tax}.00^{tax}.00^")
            out.append("^Sr. No.^Section^Transaction Date^Status of Booking^Date of Booking^Remarks^Amount Paid / Credited(Rs.)^Tax Deducted(Rs.)^TDS Deposited(Rs.)")
            out.extend(f"^{n}^{section}^{when}^{status}^{when}^-^{amount}.00^{tds}.00^{tds}.00^" for n, (when, amount, tds, status) in enumerate(items, 1))
    block(entries)
    out += ["", "^PART-II - Details of Tax Deducted at Source for 15G / 15H^", "^^^No Transactions Present^", "", "^PART-IV - Details of Tax Deducted at Source  u/s 194IA/ 194IB (For Seller/Landlord of Property)^"]
    for i, (number, who, section, paid, payments) in enumerate(sold, 1):
        out += ["Sr. No.^Acknowledgement Number^Name of Deductor^PAN of Deductor^Transaction Date^Total Transaction Amount(Rs.)^Total TDS Deposited(Rs.)",
                f"{i}^{number}^INVENTED BUYER^{who}^06-Sep-2025^{paid}.00^{sum(p[1] for p in payments)}.00",
                "^Sr. No.^TDS Certificate Number^Section^Date of Deposit^Status of Booking^Date of Booking^Demand Payment^TDS Deposited(Rs.)",
                *(f"^{n}^HCABCDE^{section}^{when}^{status}^{when}^No^{tax}.00" for n, (when, tax, status) in enumerate(payments, 1))]
    out += ["", "^PART-VI - Details of Tax Collected at Source^"]
    block(tcs)
    out += ["", "^PART-VII - Details of Paid Refund^", "^^^No Transactions Present^", "", "^PART-VIII - Details of Tax Deducted at Source  u/s 194IA/ 194IB (For Buyer/Tenant of Property)^"]
    for i, (number, who, section, paid, payments) in enumerate(bought, 1):
        out += ["Sr. No.^Acknowledgement Number^Name of Deductee^PAN of Deductee^Transaction Date^Total Transaction Amount(Rs.)^Total TDS Deposited(Rs.)^Total Amount Deposited other than TDS(Rs.)",
                f"{i}^{number}^INVENTED SELLER^{who}^31-Mar-2026^{paid}.00^{sum(p[1] for p in payments)}.00^0.00",
                "^Sr. No.^TDS Certificate Number^Section^Date of Deposit^Status of Booking^Date of Booking^Demand Payment^TDS Deposited(Rs.)^Total Amount Deposited other than TDS(Rs.)",
                *(f"^{n}^HBABCDE^{section}^{when}^{status}^{when}^No^{tax}.00^0.00" for n, (when, tax, status) in enumerate(payments, 1))]
    return "\r\n".join(out)


def form26as_pdf(entries=ENTRIES, tcs=(), collector="TAN of Collector", sold=(), bought=()) -> bytes:
    """The part headings are outside the tables, as in the portal's PDF."""
    w = [30, 150, 80, 70, 60, 65, 90, 90, 90]
    story = []
    for i, (tan, section, items) in enumerate([*entries, *tcs], 1):
        paid, tax = sum(x[1] for x in items), sum(x[2] for x in items)
        if i == len(entries) + 1:
            story.append(Paragraph("PART-VI-Details of Tax Collected at Source", SMALL))
        who = ["Name of Deductor", "TAN of Deductor"] if i <= len(entries) else ["Name of Collector", collector]
        rows = [["Sr. No.", *who, "", "", "", "Total Amount Paid / Credited", "Total Tax Deducted", "Total TDS Deposited"],
                [i, f"INVENTED PAYER {i}", tan, "", "", "", money(paid), money(tax), money(tax)]]
        rows.append(["Sr. No.", "Section", "Transaction Date", "Status of Booking", "Date of Booking", "Remarks", "Amount Paid / Credited", "Tax Deducted", "TDS Deposited"])
        rows += [[n, section, when, status, when, "-", money(a), money(t), money(t)] for n, (when, a, t, status) in enumerate(items, 1)]
        story += [_table(rows, w), Spacer(1, 10)]
    for deals, whose in ((sold, "Deductor"), (bought, "Deductee")):
        more = ["Total Amount ### Deposited other than TDS"] if whose == "Deductee" else []
        nil = ["0.00"] if more else []
        for i, (number, who, section, paid, payments) in enumerate(deals, 1):
            rows = [["Sr. No.", "Acknowledgement Number", f"Name of {whose}", "", f"PAN of {whose}", "Transaction Date", "Total Transaction Amount", "Total TDS Deposited***", *more],
                    [i, number, "INVENTED PERSON", "", who, "06-Sep-2025", f"{paid}.00", f"{sum(p[1] for p in payments)}.00", *nil],
                    ["Sr. No.", "TDS Certificate Number", "Section1", "Date of Deposit", "Status of Booking*", "Date of Booking", "Demand Payment", "TDS Deposited***", *more],
                    *([n, "HCABCDE", section, when, status, when, "No", f"{tax}.00", *nil] for n, (when, tax, status) in enumerate(payments, 1))]
            story += [_table(rows, [30, 100, 90, 60, 80, 70, 90, 90, *([90] if more else [])]), Spacer(1, 10)]
    return _pdf([Paragraph("Form 26AS", STYLES["Heading3"]), Paragraph("Annual Tax Statement under Section 203AA of the Income Tax Act, 1961", SMALL),
                 _table([["Permanent Account Number (PAN)", PAN, "Financial Year", "2025-26", "Assessment Year", "2026-27"]], [150, 80, 90, 70, 90, 70]),
                 Spacer(1, 8), Paragraph("PART-I - Details of Tax Deducted at Source", SMALL), Spacer(1, 4), *story], landscape(A4))


def ais(savings=18450, deposits=62000, dividend=24500, sale=0, advance=((15000, "14-12-2025"),), password="", wrong_details=0, salary=1500000, late_tax=(), sales=(), rent=0, turnover=0, new_kind=0) -> bytes:
    w = [30, 85, 210, 200, 45, 100]
    head = ["SR. NO.", "INFORMATION CODE", "INFORMATION DESCRIPTION", "INFORMATION SOURCE", "COUNT", "AMOUNT"]
    story = [Paragraph("Annual Information Statement (AIS)", STYLES["Heading3"]), Paragraph("Financial Year 2025-26 Assessment Year 2026-27", SMALL),
             Paragraph("Part A - General Information", STYLES["Heading4"]),
             _table([["Permanent Account Number (PAN)", "Aadhaar Number", "Name of Assessee"], [PAN, "XXXX XXXX 1234", NAME.upper()],
                     ["Date of Birth", "Mobile Number", "Address"], ["15/06/1990", "9800000000", "2 SAMPLE STREET, PUNE"]], [220] * 3, 0),
             Paragraph("Part B", STYLES["Heading4"]), Paragraph("Part B1 - Information relating to tax deducted or collected at source", SMALL)]

    def info(sr, code, about, source, items, column):
        total = sum(a for _, a in items)
        story.append(_table([head, [sr, code, about, source, len(items), f"{total:,}"]], w, 1))
        story.append(_table([["SR. NO.", "REPORTED ON", column, "STATUS"],
                             *([i, when, f"{a + (wrong_details if i == 1 else 0):,}", "Active"] for i, (when, a) in enumerate(items, 1))], [40, 200, 230, 200], 1))
        story.append(Spacer(1, 8))
    info(1, "TDS-192", "Salary received (Section 192)", f"INVENTED SOFTWARE PRIVATE LIMITED ({TAN})", [("30/06/2025", salary // 2), ("31/03/2026", salary - salary // 2)], "AMOUNT PAID/CREDITED")
    info(9, "TDS-Ann.II-SAL", "Salary (TDS Annexure II)", f"INVENTED SOFTWARE PRIVATE LIMITED ({TAN})", [("31/03/2026", salary)], "GROSS SALARY")
    info(2, "TDS-194A", 'Interest other than "Interest on securities" received (Section 194A)', f"INVENTED BANK LIMITED ({TAN2})", [("31/03/2026", deposits)], "AMOUNT PAID/CREDITED")
    story.append(Paragraph("Part B2 - Information relating to specified financial transaction (SFT)", SMALL))
    info(1, "SFT-016(SB)", "Interest income (SFT-016) - Savings", "INVENTED BANK LIMITED (AAACB2222L)", [("28/05/2026", savings)], "INTEREST AMOUNT")
    info(2, "SFT-016(TD)", "Interest income (SFT-016) - Term Deposit", "INVENTED BANK LIMITED (AAACB2222L)", [("28/05/2026", deposits)], "INTEREST AMOUNT")
    info(3, "SFT-015", "Dividend income (SFT-015)", "INVENTED MOTORS LIMITED (AAACM3333M)", [("30/08/2025", dividend)], "DIVIDEND AMOUNT")
    if rent:
        info(5, "TDS-Ann.II-HRA", "Rent/HRA claim of the tenant reported by employer (TDS Annexure II)", f"INVENTED TENANTS LIMITED ({TAN2})", [("31/03/2026", rent)], "RENT/HRA CLAIMED")
    if turnover:
        info(6, "EXC-GSTR3B", "Sales reported under GSTR-3B", "INVENTED TRADERS (AAACT5555P)", [("31/03/2026", turnover)], "TOTAL TURNOVER")
    if new_kind:
        info(7, "ABC-NEW(X)", "A line of a new kind", "INVENTED OFFICE (AAACN6666Q)", [("31/03/2026", new_kind)], "AMOUNT")
    if sale:
        info(4, "SFT-17-LES(M)", "Sale of listed equity share (Depository)", "INVENTED DEPOSITORY LIMITED (AAACD4444N)", [("10/11/2025", sale)], "SALES CONSIDERATION")
    if sales:
        _listed_sales(story, head, w, sales)
    story.append(Paragraph("Part B3 - Information relating to payment of taxes", SMALL))
    story.append(_table([["SR. NO.", "FINANCIAL YEAR", "MAJOR HEAD", "MINOR HEAD", "TAX (A)", "SURCHARGE (B)", "EDUCATION CESS (C)", "OTHERS (D)", "TOTAL (A+B+C+D)", "BSR CODE",
                          "DATE OF DEPOSIT", "CHALLAN SERIAL NUMBER"],
                         *([i, "2025-26", "Income Tax (Other than Companies) (0021)", "Advance tax (100)", f"{a:,}", "0", "0", "0", f"{a:,}", "0510001", when, "00123"]
                           for i, (a, when) in enumerate(advance, 1)),
                         *([9, "2024-25", "Income Tax (Other than Companies)", "Self Assessment", f"{a:,}", "0", f"{a // 25:,}", "0", f"{a + a // 25:,}", "0510016", when, "70143"]
                           for a, when in late_tax)], [28, 50, 85, 65, 55, 55, 55, 50, 60, 50, 60, 60], 1))
    return _pdf(story, landscape(A4), password)


def _listed_sales(story, head, w, sales, code="SFT-17-LES(M)") -> None:
    """In the portal's layout. Each sale: date, class, term, price, cost, value in 2018, status."""
    total = sum(x[3] for x in sales if x[6] == "Active")
    story.append(_table([head, [5, code, "Sale of listed equity share (Depository)", "INVENTED DEPOSITORY LIMITED (AAACD4444N)", len(sales), f"{total:,}.00"]], w, 1))
    names = ["SR. NO.", "DATE OF SALE/ TRANSFER", "SECURITY NAME (SECURITY CODE)", "SECURITY CLASS", "DEBIT TYPE", "CREDIT TYPE", "ASSET TYPE", "QUANTITY", "SALE PRICE PER UNIT",
             "SALES CONSIDERATION", "COST OF ACQUISITION", "UNIT FMV", "FAIR MARKET VALUE", "INDEXED COST OF ACQUISITION", "STATU S"]
    story.append(_table([names, *([i, when, "INVENTED MOTORS LIMITED EQ(INE000X01010)", kind, "Market", "Market", f"{term} term", "10.00", f"{price / 10:,.2f}", f"{price:,}", f"{cost:,.2f}",
                                   f"{old / 10:,.2f}" if old else "0", f"{old:,.2f}" if old else "0", "0", status] for i, (when, kind, term, price, cost, old, status) in enumerate(sales, 1))],
                        [26, 58, 66, 52, 38, 42, 38, 54, 40, 84, 68, 36, 52, 68, 40], 1))


def prefill(dob="1990-06-15", residence="RES", savings=18450) -> dict:
    return {"personalInfo": {"pan": PAN, "dob": dob, "assesseeName": {"firstName": "ASHA", "surNameOrOrgName": "EXAMPLE"},
                             "filingStatus": {"residentialStatus": residence}},
            "form26as": {}, "insights": {"intrstFrmSavingBank": savings}}


def ais_content(savings=18450, deposits=62000, dividend=24500, sale=0, advance=((15000, "14/12/2025"),), wrong_details=0, year="2025-26", code="SFT-015", feedback=0, heading=None) -> dict:
    """What is inside the portal's AIS data file. Labels come as names or as plain text, so both are used."""
    def element(code, about, source, items, column):
        return {"title": about, "l2": {"columnLabel": [{"name": x} for x in ("Information Category", "Information Code", "Information Description", "Information Source", "Count", "Amount",
                                                                         "Information Category Code", "Derived Amount", "Qualifies For")],
                                       "columnData": [["Category", code, about, source, str(len(items)), f"{(total := sum(a for _, a in items)):,}", "CAT1", f"{total + feedback:,}", ""]]},
                "l1Src": source, "l1": {"columnLabel": ["SR. NO.", "REPORTED ON", column, "STATUS"],
                                        "columnData": [[str(i), when, f"{a + (wrong_details if i == 1 else 0):,}", "Active"] for i, (when, a) in enumerate(items, 1)]}}
    sft = [element("SFT-016(SB)", "Interest income (SFT-016) - Savings", "INVENTED BANK LIMITED (AAACB2222L)", [("28/05/2026", savings)], "INTEREST AMOUNT"),
           element("SFT-016(TD)", "Interest income (SFT-016) - Term Deposit", "INVENTED BANK LIMITED (AAACB2222L)", [("28/05/2026", deposits)], "INTEREST AMOUNT"),
           element(code, f"Dividend income ({code})", "INVENTED MOTORS LIMITED (AAACM3333M)", [("30/08/2025", dividend)], "DIVIDEND AMOUNT")]
    if sale:
        sft.append(element("SFT-17-LES(M)", "Sale of listed equity share (Depository)", "INVENTED DEPOSITORY LIMITED (AAACD4444N)", [("10/11/2025", sale)], "SALES CONSIDERATION"))
    paid = {"title": "Payment of taxes", "columnLabel": ["Financial Year", "Major Head", "Minor Head", "Tax (A)", "Surcharge (B)", "Education Cess (C)", "Others (D)",
                                                         "Total (A+B+C+D)", "BSR Code", "Date Of Deposit", "Challan Serial Number", "Challan Identification Number"],
            "columnData": [["2025-26", "Income Tax (Other than Companies) (0021)", "Advance tax (100)", f"{a:,}", "0", "0", "0", f"{a:,}", "0510001", when, "00123", "051000100123"]
                           for a, when in advance]}
    return {"metadata": {"version": "1.0"}, "header": heading or {"columnLabel": ["Financial Year (F.Y.)", "Assessment Year (A.Y.)"], "columnData": [year, f"20{year[-2:]}-{int(year[-2:]) + 1}"]},
            "partA": {"columnLabel": ["Permanent Account Number (PAN)", "Name of Assessee", "Date of Birth"], "columnData": [PAN, NAME.upper(), "15/06/1990"]},
            "partB": {"sections": [{"title": "Part B2-Information relating to specified financial transaction (SFT)", "elements": sft},
                                   {"title": "Part B3-Information relating to payment of taxes", "elements": [paid]}]}}


def ais_file(password="abcpe1234f15061990", **figures) -> str:
    """The same, locked as the portal does it. Written with openssl's own functions, apart from the app's code."""
    import base64
    import hashlib
    import json
    import subprocess
    start, salt = bytes(range(16)), bytes(range(100, 116))
    key = hashlib.pbkdf2_hmac("sha256", f"{password[:10]}GQ39%*g{password[10:]}".encode(), salt, 1000, 32)
    data = subprocess.run(["openssl", "enc", "-aes-256-cbc", "-K", key.hex(), "-iv", start.hex()], input=json.dumps(ais_content(**figures)).encode(), capture_output=True, check=True).stdout
    return start.hex() + salt.hex() + base64.b64encode(data).decode()
