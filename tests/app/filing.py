"""Answers the return file's questions with invented details, the way a user would."""
import json
import re

from app.filing.make import Made, make

WORDS = {"PAN": "ABCPE1234F", "TAN": "DELA12345B", "IFSC": "SBIN0001234", "Aadhaar": "", "PIN": "110001", "Mobile number": "9876543210", "country code": "91", "Email": "test@example.com", "BSR": "1234567", "serial": "12345", "vehicle": "DL01AB1234", "ISIN": "INE001A01036"}


def answer(question: dict, place=None) -> str:
    label, kind = question["label"], question["kind"]
    if question["group"] == "Business" and question["hint"]:
        return question["hint"]  # the case knows it; the user only confirms it
    if "acknowledgement number of the report" in label:
        return "123456789012345"
    if question["group"] == "Audit" and kind == "date":
        return "2026-06-30"
    if "are books of account kept" in label:
        return "Y"
    if question["group"] == "Balance sheet":
        return "0"
    if found := re.search(r"gross profit, before the expenses that leave a net profit of Rs (\d+)", label):
        return found[1]
    if question["group"] == "Accounts" and kind == "amount":
        return re.search(r"Rs (-?\d+) that no line", label)[1] if "that no line of the accounts" in label else "0"
    if question["group"] == "Form 10-IEA" and kind != "choice":
        return "2026-06-10" if kind == "date" else "123456789012345"
    if kind == "choice":
        choices = question["choices"]
        for wish in ("N", "NO", "19", "91", "SB", "true", "2"):
            if wish in choices and not (wish == "2" and len(choices) > 3):
                return wish
        return next(iter(choices))
    if kind == "count":
        return "0" if "Enter 0" in label else "1"
    if kind == "date":
        return "2025-08-10" if question["group"] == "Dates" else "2020-06-15"
    if kind in ("amount", "number"):
        big = any(w in label for w in ("sale price", "Salary on which", "before TDS", "loan amount", "receipts before expenses"))
        return "99000000" if big else "0" if any(w in label for w in ("perquisites", "profits in lieu")) else "50" if "share" in label else "0" if "Dividend received" in label else next(w for w in ("110001", "9876543210", "91", "1000") if _fits(w, label))
    for word, value in WORDS.items():
        if re.search(rf"\b{word}\b", label) and value:
            return value
    return "123456789012" if "number" in label or "PRAN" in label else "Test"


def _fits(value: str, label: str) -> bool:
    return {"110001": "PIN" in label, "9876543210": "Mobile number" in label, "91": "country code" in label}.get(value, True)


def answered(form: str, inputs: dict, regime: str, prefilled: dict | None = None, typed: dict | None = None, final: bool = True) -> tuple[Made, dict]:
    """Keeps answering until nothing more is asked."""
    typed = dict(typed or {})
    for _ in range(12):
        made = make(form, json.loads(json.dumps(inputs)), regime, prefilled, typed, final)
        asked = [q for q in made.missing if not q["optional"] and q["key"] not in typed]
        if not asked:
            break
        typed |= {q["key"]: answer(q) for q in asked}
    return made, typed


def supported(inputs: dict) -> dict:
    """An invented ITR-2 case without the parts that the return file does not cover yet."""
    out = {k: v for k, v in inputs.items() if k not in ("status", "residence", "withdrawn_exemptions", "income_of_others", "pass_through", "spouse_income_5a", "minimum_tax_credits", "foreign_income", "retirement_accounts_abroad",
                                                      "startup_shares", "tds_details", "late_loss_allowed", "relief_section_89")}
    other = {k: v for k, v in (out.get("other_sources") or {}).items() if k not in ("compensation_interest", "compensation_under_2013_act", "provident_fund_withdrawn_early", "treaty_income")}
    other["flat_rate_income"] = [x | {"treaty": None} for x in other.get("flat_rate_income") or [] if x["kind"] in ("lottery", "online_games")]
    deductions = {k: v for k, v in (out.get("deductions") or {}).items() if k not in ("section_80qqb", "section_80rrb")}
    sales = [{k: v for k, v in s.items() if k not in ("special_section", "treaty", "foreign_currency", "enhanced_compensation")} for s in out.get("sales") or [] if s["kind"] not in ("business_undertaking", "depreciated_asset")]
    disclosures = {k: v for k, v in (out.get("disclosures") or {}).items() if k != "has_foreign_assets"}
    return {**out, "other_sources": other, "deductions": deductions, "sales": sales, "disclosures": disclosures}
