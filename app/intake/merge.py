"""One set of facts from all documents. The same income in two documents counts once, and every mismatch is reported."""
import re
from collections import defaultdict
from typing import NamedTuple

from .copies import one_copy_of_each
from .money import rupees as _rupees
from .sales import listed_sales, listed_total, long_term_gain

TOLERANCE = 10


class Value(NamedTuple):
    document: str  # form16, form26as, ais, prefill
    source: str  # employer's TAN for a Form 16
    field: str
    group: str
    value: int | str
    file: str = ""  # which upload it came from


class Merged(NamedTuple):
    inputs: dict  # in the engine's own names
    origins: dict  # input path -> where it came from
    notes: list[dict]  # {"level": "mismatch" or "missing" or "info", "text"}
    signals: dict[str, list[str]]  # question id -> what in the documents points to a yes


def _bank(name: str) -> str:
    return re.sub(r"[^A-Z]", "", re.sub(r"\b(LIMITED|LTD|THE)\b|\(.*?\)", "", name.upper()))


def merge(values: list[Value]) -> Merged:
    inputs: dict = {}
    origins: dict = {}
    notes: list[dict] = []
    by_doc: dict[str, list[Value]] = defaultdict(list)

    def note(level: str, text: str) -> None:
        notes.append({"level": level, "text": text})
    for v in one_copy_of_each(values, note):
        by_doc[v.document].append(v)
    credits = _tax_credits(by_doc["form26as"])
    _salaries(by_doc, credits, inputs, origins, note)
    _deductions(by_doc["form16"], inputs, origins, note)
    _other_income(by_doc, inputs, origins, note)
    _tax_paid(by_doc, credits, inputs, origins, note)
    if sales := listed_sales(by_doc["ais"], note):
        inputs["sales"], origins["sales"] = sales, "AIS: shares and equity funds sold"
    for v in by_doc["prefill"]:
        if v.field == "date_of_birth":
            inputs["date_of_birth"], origins["date_of_birth"] = v.value, "Prefilled return"
    signals = _signals(by_doc, credits)
    if rent := signals.get("rent"):
        note("missing", f"{'. '.join(rent)}. Rent is not in the income yet, and one rent can be listed more than once. Enter it under House property, or under Other sources if it was for machinery")
    if gain := long_term_gain(inputs.get("sales", [])):
        signals.setdefault("gain_112a", []).append(f"The AIS adds up to {_rupees(gain)}")
    if total := listed_total(by_doc["ais"]):
        signals["more_sales"] = [total]
    return Merged(inputs, origins, notes, signals)


def _tax_credits(values: list[Value]) -> dict[tuple[str, str], dict]:
    """(TAN, section) -> {"paid", "tax"} from Form 26AS."""
    out: dict[tuple[str, str], dict] = defaultdict(lambda: {"paid": 0, "tax": 0})
    for v in values:
        tan, _, section = v.group.partition(" ")
        out[tan, section]["paid" if v.field.startswith("paid") else "tax"] += int(v.value)
    return dict(out)


def _salaries(by_doc, credits, inputs, origins, note) -> None:
    employers: dict[str, dict[str, int]] = defaultdict(dict)
    for v in by_doc["form16"]:
        if employers[v.source].setdefault(v.field, int(v.value)) != int(v.value):
            note("mismatch", f"Two Form 16s of employer {v.source} give different figures for {v.field.replace('_', ' ')}. The first was used")
    salaries = []
    for tan, f in employers.items():
        if "gross_salary" not in f:
            note("missing", f"The Form 16 of employer {tan} has no salary details. Add its Part B")
            continue
        s, where = {"gross_salary": f["gross_salary"]}, f"salaries[{len(salaries) + 1}]"
        origins[f"{where}.gross_salary"] = f"Form 16 of {tan}"
        old_only = sum(f.get(k, 0) for k in ("exempt_hra", "exempt_travel", "exempt_special"))
        if old_only:
            s["other_exempt_allowances_old_regime_only"] = old_only
            origins[f"{where}.other_exempt_allowances_old_regime_only"] = f"Form 16 of {tan}: HRA, travel and special allowances as exempted by the employer"
        if f.get("exempt_hra"):
            s["hra_received"] = 0  # the exempt part is already counted above
        retirement = {"gratuity": f.get("exempt_gratuity", 0), "leave_encashment": f.get("exempt_leave", 0), "commuted_pension": f.get("exempt_pension", 0)}
        if any(retirement.values()):
            s |= {"exempt_allowances_both_regimes": sum(retirement.values()), "retirement_pay": {k: v for k, v in retirement.items() if v}}
            origins[f"{where}.exempt_allowances_both_regimes"] = f"Form 16 of {tan}"
        for field, name in (("professional_tax", "professional_tax"), ("d80ccd2", "employer_nps_80ccd2"), ("entertainment", "entertainment_allowance")):
            if field in f:
                s[name], origins[f"{where}.{name}"] = f[field], f"Form 16 of {tan}"
        if f.get("exempt_other"):
            note("missing", f"Form 16 of {tan} shows {_rupees(f['exempt_other'])} of other exemptions without saying what they are. They were not counted")
        if f.get("other_employer_salary"):
            note("info", f"Form 16 of {tan} includes {_rupees(f['other_employer_salary'])} of salary from another employer. That employer's own Form 16 is needed")
        salaries.append(s)
        on_26as = credits.get((tan, "192"))
        if on_26as and "tds" in f and abs(on_26as["tax"] - f["tds"]) > TOLERANCE:
            note("mismatch", f"Tax deducted by {tan} is {_rupees(f['tds'])} in Form 16 but {_rupees(on_26as['tax'])} in 26AS. 26AS was used, as the department goes by it")
        elif credits and not on_26as and f.get("tds"):
            note("mismatch", f"Form 16 of {tan} shows {_rupees(f['tds'])} of tax, but 26AS has nothing from this employer")
        if on_26as and on_26as["paid"] > f["gross_salary"] + f.get("other_employer_salary", 0) + TOLERANCE:
            note("mismatch", f"26AS shows {_rupees(on_26as['paid'])} paid by {tan}, more than the {_rupees(f['gross_salary'])} in Form 16")
    for (tan, section), c in credits.items():
        if section == "192" and tan not in employers:
            salaries.append({"gross_salary": c["paid"]})
            origins[f"salaries[{len(salaries)}].gross_salary"] = f"26AS: no Form 16 from {tan}"
            note("missing", f"26AS shows salary of {_rupees(c['paid'])} from {tan}, but there is no Form 16 for it. Add it: exemptions and professional tax are only there")
    if salaries:
        inputs["salaries"] = salaries


def _deductions(values: list[Value], inputs, origins, note) -> None:
    """Two employers often list the same investments, so the larger figure is used, not the sum."""
    highest: dict[str, int] = {}
    for v in values:
        if v.field.startswith("d80") and v.field != "d80ccd2":
            if v.field in highest and highest[v.field] != int(v.value):
                note("mismatch", f"Two employers show different amounts for {v.field[1:].upper()}. The larger one was used; add them if they are separate payments")
            highest[v.field] = max(highest.get(v.field, 0), int(v.value))
    out = {}
    if c := highest.get("d80c", 0) + highest.get("d80ccc", 0):
        out["section_80c"] = c
    for field, name in (("d80ccd1", "section_80ccd1"), ("d80ccd1b", "section_80ccd1b"), ("d80e", "section_80e")):
        if highest.get(field):
            out[name] = highest[field]
    for name in out:
        origins[f"deductions.{name}"] = "Form 16"
    if highest.get("d80d"):
        note("missing", f"Form 16 shows {_rupees(highest['d80d'])} of health insurance (80D) but not for whom. Enter it as self and family, or parents")
    if highest.get("d80g"):
        note("missing", f"Form 16 shows {_rupees(highest['d80g'])} of donations (80G). Enter it under the right kind: 50% or 100%, with or without a limit")
    if out:
        inputs["deductions"] = out


def _other_income(by_doc, inputs, origins, note) -> None:
    reported, taxed = defaultdict(lambda: defaultdict(int)), defaultdict(lambda: defaultdict(int))
    savings = 0
    for v in by_doc["ais"]:
        if v.field == "SFT-016(SB)":
            savings += int(v.value)
        elif v.field.startswith("SFT-016"):
            reported["deposit_interest"][_bank(v.group)] += int(v.value)
        elif v.field.startswith("SFT-015"):
            reported["dividend"][_bank(v.group)] += int(v.value)
        elif v.field == "TDS-194A":
            taxed["deposit_interest"][_bank(v.group)] += int(v.value)
        elif v.field in ("TDS-194", "TDS-194K"):
            taxed["dividend"][_bank(v.group)] += int(v.value)
    out = {}
    if savings:
        out["savings_interest"], origins["other_sources.savings_interest"] = savings, "AIS"
    for name, words in (("deposit_interest", "interest"), ("dividend", "dividend")):
        total = 0
        for bank in dict.fromkeys([*reported[name], *taxed[name]]):
            a, b = reported[name].get(bank, 0), taxed[name].get(bank, 0)
            total += max(a, b)
            if a and b and abs(a - b) > TOLERANCE:
                note("mismatch", f"One payer reported {_rupees(a)} and {_rupees(b)} of {words} in two places of the AIS. The larger was used, and counted once")
        left = [n for n in reported[name] if n not in taxed[name]]
        for payer in [n for n in taxed[name] if n not in reported[name]]:  # every payer with tax details also reports the income, sometimes under another spelling
            twin = next((n for n in left if n and payer and reported[name][n] == taxed[name][payer]), None)
            if twin:
                left.remove(twin)
                total -= taxed[name][payer]
                note("mismatch", f"The AIS has {_rupees(taxed[name][payer])} of {words} under two payer names, {payer.title()} and {twin.title()}. It was counted once. Add it if these are two payers")
        if total:
            out[name], origins[f"other_sources.{name}"] = total, "AIS: each payer counted once"
    if early := max(sum(int(v.value) for v in by_doc["ais"] if v.field == "TDS-192A"), sum(c["paid"] for (_, s), c in _tax_credits(by_doc["form26as"]).items() if s == "192A")):
        note("missing", f"{_rupees(early)} was withdrawn from the provident fund with tax deducted u/s 192A, which is done only if the withdrawal is taxable: less than five years of service. "
                        "It is not in the income yet. Enter it under Other sources, provident fund withdrawn early")
    if not by_doc["ais"]:
        credits = _tax_credits(by_doc["form26as"])
        for name, sections in (("deposit_interest", ("194A",)), ("dividend", ("194", "194K"))):
            if total := sum(c["paid"] for (_, s), c in credits.items() if s in sections):
                out[name], origins[f"other_sources.{name}"] = total, "26AS"
                note("missing", f"{_rupees(total)} of {name.replace('_', ' ')} comes from 26AS, which lists only income with tax deducted. Add the AIS for the rest")
    hint = next((int(v.value) for v in by_doc["prefill"] if v.field == "savings_interest_hint"), None)
    if hint is not None and by_doc["ais"] and abs(hint - savings) > TOLERANCE:
        note("missing", f"The prefilled return shows {_rupees(hint)} of savings interest, but the AIS lists none. It was not counted: enter it if it was received") if not savings else \
            note("mismatch", f"Savings interest is {_rupees(savings)} in the AIS but {_rupees(hint)} in the prefilled return. The AIS was used")
    if out:
        inputs["other_sources"] = out


def _tax_paid(by_doc, credits, inputs, origins, note) -> None:
    if by_doc["form26as"]:
        inputs["tds_tcs"], origins["tds_tcs"] = sum(c["tax"] for c in credits.values()), "26AS: all booked TDS and TCS"
    elif tds := {v.source: int(v.value) for v in by_doc["form16"] if v.field == "tds"}:
        inputs["tds_tcs"], origins["tds_tcs"] = sum(tds.values()), "Form 16"
        note("missing", "Tax deducted is from Form 16 only. Add 26AS to include tax deducted by banks and others")
    for v in by_doc["ais"]:
        if v.field == "tax_of_other_year":
            note("info", f"The AIS lists {_rupees(int(v.value))} of tax paid for {v.group.split()[0]}. It belongs to that year's return and was not counted")
    for name in ("advance_tax", "self_assessment_tax"):
        paid = [{"paid_on": v.group, "amount": int(v.value)} for v in by_doc["ais"] if v.field == name]
        if paid:
            inputs[name], origins[name] = paid, "AIS"


SECTION_SIGNALS = [("business", r"194(J|C|H|O|M|R|D)", "fees, contract, commission or online sales"), ("sold_property", r"194IA", "sale of land or a building"),
                   ("crypto", r"194S", "sale of crypto"), ("special", r"194(B|BB|BA)$", "winnings"), ("rare", r"194N", "cash withdrawals"),
                   ("residence", r"195|196", "payments to a non-resident"), ("rent", r"194(I(\([ab]\))?|IB)$", "rent received")]
CODE_SIGNALS = [("sold", r"SFT-?0?1(7|8)(?!.*PUR)", "sale of shares or funds"), ("sold_property", r"SFT-?012(?!\(P)|TDS-194IA(?!\(P)", "sale of property"),
                ("business", r"TDS-194(J|C|H|O|M|R|D)", "fees, contract, commission or online sales"), ("crypto", r"TDS-194S", "sale of crypto"),
                ("special", r"TDS-194B", "winnings"), ("foreign", r"TCS-206CQ", "money sent abroad"), ("business", r"EXC-GSTR(1|3B)$", "sales reported under GST"),
                ("rent", r"TDS-194(I(\([AB]\))?|IB)$", "rent received"), ("rent", r"TDS-ANN\.II-HRA", "rent a tenant told their employer about")]


def _signals(by_doc, credits) -> dict[str, list[str]]:
    out: dict[str, list[str]] = defaultdict(list)
    for (_, section), c in credits.items():
        for question, pattern, what in SECTION_SIGNALS:
            if re.match(pattern, section):
                out[question].append(f"26AS shows {_rupees(c['paid'])} u/s {section}: {what}")
    for v in by_doc["ais"]:
        for question, pattern, what in CODE_SIGNALS:
            if re.match(pattern, v.field):
                out[question].append(f"AIS shows {_rupees(int(v.value))} under {v.field}: {what}")
    return {k: list(dict.fromkeys(v)) for k, v in out.items()}
