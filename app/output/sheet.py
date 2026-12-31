"""The computation sheet for a client, as a PDF: each head with its working, then tax, interest and tax paid. It only prints what the engine and `explain` say."""
from datetime import date
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from prosperr.itr2.business_losses import POOLS

from ..results.explain import loss_name
from ..results.lines import LINES
from .business import profit_rows

INK, SOFT, RULE = colors.HexColor("#1c2733"), colors.HexColor("#5b6773"), colors.HexColor("#c9d0d7")
WIDTHS = [118 * mm, 32 * mm, 32 * mm]
HEADINGS = {"Income": "Computation of total income", "Tax": "Tax on total income", "Interest and fee": "Interest and late fee", "Payment": "Tax paid and balance"}
TOTALS = {"gross_total_income", "total_income", "net_tax", "total_liability", "tax_payable", "refund"}
ALWAYS = {"gross_total_income", "total_income", "net_tax", "total_liability"}
LESS = {"losses_set_off", "total_deductions", "rebate_87A", "relief_89", "foreign_tax_relief", "relief_share_of_association", "tds_tcs", "advance_tax", "self_assessment_tax"}
HEAD_LOSS = {"income_from_house_property": ("house_property_loss",), "income_from_other_sources": ("other_sources_loss",), "income_from_business": ("business_loss", "this_years_depreciation")}
LOSS_WORDS = {"income_from_house_property": "House property loss", "income_from_other_sources": "Other sources loss", "income_from_business": "Business loss or depreciation"}
RARE = ("Raised to minimum tax", "Minimum tax credit", "Tax on start-up shares", "Tax cannot go below")  # in the working of net tax, with no line of their own
ABOUT = {"gross_salary"}  # shown inside the next line's working
REGIME = {"new": "New regime", "old": "Old regime"}
KINDS = {"listed_equity": "Listed shares and equity funds", "listed_security": "Listed bonds and other listed securities", "debt_fund_or_unlisted_bond": "Debt funds and unlisted bonds",
         "land_or_building": "Land or building", "unlisted_shares": "Unlisted shares", "other_asset": "Gold, foreign shares and other assets",
         "business_undertaking": "Business undertaking", "depreciated_asset": "Depreciated asset"}


def indian(n: int) -> str:
    """1234567 gives 12,34,567, and a minus is shown as brackets."""
    s, out = str(abs(int(n))), ""
    s, out = s[:-3], s[-3:]
    while s:
        s, out = s[:-2], f"{s[-2:]},{out}"
    return f"({out})" if n < 0 else out


def _day(d) -> str:
    return f"{date.fromisoformat(str(d)):%d %b %Y}" if d else ""


def _text(s: str, size: float = 8.5, color=INK, bold: bool = False, indent: float = 0, after: float = 0, right: bool = False) -> Paragraph:
    style = ParagraphStyle("x", fontName="Helvetica-Bold" if bold else "Helvetica", fontSize=size, leading=size * 1.3, textColor=color, leftIndent=indent, spaceAfter=after, alignment=2 if right else 0)
    return Paragraph(escape(s.replace("₹", "Rs ").replace("−", "-")), style)


def _table(rows: list[list], widths: list, extra: list = ()) -> Table:
    return Table(rows, colWidths=widths, repeatRows=0, style=TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "BOTTOM"), ("TOPPADDING", (0, 0), (-1, -1), 1.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.6),
        ("LEFTPADDING", (0, 0), (-1, -1), 2), ("RIGHTPADDING", (0, 0), (-1, -1), 2), *extra]))


def _amount(n: int, bold: bool = False) -> Paragraph:
    return _text(indian(n), bold=bold, right=True)


def _words(name: str) -> str:
    return name.replace("_", " ").capitalize()


def _head_losses(result: dict) -> dict[str, int] | None:
    """This year's loss of each head that was set off. None for ITR-1 and ITR-4, where the loss is already limited."""
    if "losses_set_off" not in result:
        return None
    names = {x for own in HEAD_LOSS.values() for x in own}
    return {k: v for k, v in result["losses_set_off"].items() if k in names}


def _unused(name: str, value: int, used: dict, result: dict) -> int:
    """What is left of this year's loss of a head. The business line is what is left of all businesses together, so its losses are counted apart."""
    loss = result["business"]["losses_and_unused_depreciation"] if name == "income_from_business" else -value
    return loss - sum(used.get(k, 0) for k in HEAD_LOSS[name])


def _other_income(result: dict):
    """Income that the engine keeps apart from the heads: race horses, winnings, dividends of a non-resident and the like."""
    if result.get("race_horses", 0) > 0:
        yield "Income from race horses", result["race_horses"]
    taken = result.get("losses_set_off_against", {}).values()  # the engine gives this income after losses, and they have their own line
    if isinstance(special := result.get("tax_at_special_rates"), dict):
        for name in dict.fromkeys([*special, *(k for x in taken for k in x)]):
            before = special.get(name, {}).get("income", 0) + sum(x.get(name, 0) for x in taken)
            if before and name not in POOLS and not name.startswith(("short_term", "long_term", "crypto")):
                yield f"{_words(name)}, at a special rate", before


def rows_of(workings: list[dict], part: str, result: dict) -> list[tuple[str, str, int | None]]:
    """(what it is: line, step, sum or total; its words; the amount) for one part of the sheet. What is taken off is negative, so the lines add up to each total.
    `result` is the engine's, for this regime."""
    parts, out, used = {name: p for name, _, p in LINES}, [], _head_losses(result)
    for w in workings:
        name, value, sign = w["line"], w["value"], -1 if w["line"] in LESS else 1
        if parts[name] != part or name in ABOUT:
            continue
        steps = [] if name in TOTALS or not w["adds_up"] else [(s["text"], sign * s["amount"]) for s in w["steps"] if s["amount"]]
        if name == "losses_set_off" and used:  # these already stand above, as a head with a loss
            value -= sum(used.values())
            steps = [s for s in steps if s[0] not in (loss_name(k) for k in used)]
        if name == "net_tax":
            out += [("line", s["text"], s["amount"]) for s in w["steps"] if s["amount"] and s["text"].startswith(RARE)]
        if value or name in ALWAYS:
            words = f"Less: {w['label'][0].lower()}{w['label'][1:]}" if sign < 0 and not w["label"][:2].isupper() else f"Less: {w['label']}" if sign < 0 else w["label"]
            if len(steps) > 1 or steps and name.startswith(("interest", "fee")):
                out += [("line", words, None), *(("step", *s) for s in steps), ("sum", "", sign * value)]
            else:
                out.append(("total" if name in TOTALS else "line", words, sign * value))
        if used is not None and name in HEAD_LOSS and (unused := _unused(name, value, used, result)) > 0:
            out.append(("line", f"{LOSS_WORDS[name]} that cannot be used this year", unused))
        if name == "income_from_salary" and result.get("salary_of_spouse_taxed_here"):
            out.append(("line", "Salary of the spouse, taxed with this income", result["salary_of_spouse_taxed_here"]))
        if name == "income_from_other_sources":
            out += [("line", words, amount) for words, amount in _other_income(result)]
    return out


def _part(workings: list[dict], part: str, result: dict) -> list:
    rows, styles = [[_text(HEADINGS[part], 9.5, bold=True), _text("Working (Rs)", 7.5, SOFT, right=True), _text("Amount (Rs)", 7.5, SOFT, right=True)]], [("LINEBELOW", (0, 0), (-1, 0), 0.8, INK)]
    for kind, words, amount in rows_of(workings, part, result):
        at = len(rows)
        if kind == "step":
            rows.append([_text(words, 8, SOFT, indent=10), _text(indian(amount), 8, SOFT, right=True), ""])
        elif kind == "sum":  # the head's figure stands on its last step
            rows[-1][2] = _amount(amount)
            styles.append(("LINEBELOW", (1, at - 1), (1, at - 1), 0.4, RULE))
        else:
            rows.append([_text(words, bold=kind == "total"), "", "" if amount is None else _amount(amount, kind == "total")])
            if kind == "total":
                styles += [("LINEABOVE", (2, at), (2, at), 0.5, INK), ("LINEBELOW", (2, at), (2, at), 0.5, INK)]
    return [_table(rows, WIDTHS, styles), Spacer(1, 4 * mm)] if len(rows) > 1 else []


def _businesses(result: dict) -> list:
    """ITR-3: from the books to the taxable profit, business by business."""
    out = []
    for b in (result.get("business") or {}).get("businesses", []):
        rows = [[_text(b["name"], bold=True), ""], *([_text(words, 8, SOFT, indent=10), _text(indian(amount), 8, SOFT, right=True)] for words, amount in profit_rows(b)),
                [_text("Taxable profit" if b["profit"] >= 0 else "Loss", bold=True), _amount(b["profit"], bold=True)]]
        out += [_table(rows, [150 * mm, 32 * mm], [("LINEABOVE", (1, len(rows) - 1), (1, len(rows) - 1), 0.5, INK)]), Spacer(1, 2 * mm)]
    return [_text("Profit of each business", 9.5, bold=True, after=2), *out, Spacer(1, 2 * mm)] if out else []


def _sales(inputs: dict) -> list:
    sales = inputs.get("sales") or []
    if not sales:
        return []
    head = ["Asset sold", "Bought", "Sold", "Sale price", "Cost and expenses"]
    rows = [[_text(h, 7.5, bold=True, right=i > 2) for i, h in enumerate(head)]]
    for s in sales:
        spent = s.get("cost", 0) + s.get("transfer_expenses", 0) + sum(x["amount"] for x in s.get("improvements") or [])
        rows.append([_text(KINDS[s["kind"]], 8), _text(_day(s.get("bought_on")) or {"long": "Long term", "short": "Short term"}.get(s.get("term"), ""), 8), _text(_day(s.get("sold_on")), 8),
                     _text(indian(s["sale_price"]), 8, right=True), _text(indian(spent), 8, right=True)])
    return [_text("Assets sold", 9.5, bold=True, after=2), _table(rows, [66 * mm, 28 * mm, 28 * mm, 30 * mm, 30 * mm], [("LINEBELOW", (0, 0), (-1, 0), 0.8, INK), ("LINEBELOW", (0, 1), (-1, -1), 0.25, RULE)]),
            _text("As entered, before any exemption, indexation or 31 January 2018 value.", 7.5, SOFT), Spacer(1, 4 * mm)]


def _regimes(lines: dict[str, dict]) -> list:
    if len(lines) < 2:
        return []
    rows = [[_text("Both regimes compared", 9.5, bold=True), *(_text(REGIME[g], 7.5, bold=True, right=True) for g in lines)]]
    for name, label in (("total_income", "Total income"), ("net_tax", "Net tax"), ("total_liability", "Tax, interest and fee")):
        if all(name in own for own in lines.values()):
            rows.append([_text(label), *(_amount(own[name]) for own in lines.values())])
    return [_table(rows, WIDTHS, [("LINEBELOW", (0, 0), (-1, 0), 0.8, INK)]), Spacer(1, 4 * mm)]


def _head(who: dict[str, str], state: dict, year: str) -> list:
    inputs = state["inputs"]
    facts = [("Name", who.get("name")), ("PAN", who.get("pan")), ("Year", year), ("Return form", state["form"]["form"]), ("Regime", REGIME[who["regime"]]),
             ("Date of birth", _day(inputs.get("date_of_birth"))), ("Filing date", _day(inputs.get("filing_date")))]
    pairs = [(k, v) for k, v in facts if v]
    cells = [x for k, v in pairs for x in (_text(k, 8, SOFT), _text(v, 8.5, bold=k == "Name"))]
    cells += [""] * (-len(cells) % 4)
    return [_text("Computation of income and tax", 15, bold=True, after=4), _table([cells[i:i + 4] for i in range(0, len(cells), 4)], [24 * mm, 67 * mm, 24 * mm, 67 * mm]), Spacer(1, 5 * mm)]


def sheet(state: dict, regime: str, year: str, name: str = "", pan: str = "") -> bytes:
    """`state` is what `work` returns. The name and PAN are printed and kept nowhere."""
    final, workings = state["result"]["final"], state["workings"][regime]

    def every_page(canvas, doc) -> None:
        canvas.setFillColor(SOFT)
        canvas.setFont("Helvetica", 7.5)
        canvas.drawString(14 * mm, 9 * mm, "Final" if final else "DRAFT: open questions can still change these figures")
        canvas.drawRightString(A4[0] - 14 * mm, 9 * mm, f"Page {doc.page}")
    out = BytesIO()
    doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=14 * mm - 6, rightMargin=14 * mm - 6, topMargin=12 * mm, bottomMargin=16 * mm, title="Computation of income and tax", author="Prosperr")
    story = _head({"name": name, "pan": pan, "regime": regime}, state, year)
    for part in ("Income", "Tax", "Interest and fee", "Payment"):
        story += _part(workings, part, state["result"][f"{regime}_regime"])
    doc.build([*story, *_regimes(state["lines"]), *_businesses(state["result"][f"{regime}_regime"]), *_sales(state["inputs"])], onFirstPage=every_page, onLaterPages=every_page)
    return out.getvalue()
