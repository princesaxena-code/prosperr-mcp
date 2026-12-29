"""Chapter VI-A for ITR-2: the shared deductions, less those that a non-resident or a family cannot claim, plus royalties."""
from ..common import RULES, in_words, to_date
from ..deductions import chapter_via_deductions
from .models import Itr2Taxpayer

NOT_FOR_FAMILIES = {  # sections open to individuals only
    "section_80ccd1": 0, "section_80ccd1b": 0, "section_80e": 0, "section_80ee": 0, "section_80eea": 0, "section_80eeb": 0,
    "section_80u": "none", "section_80d_parents": 0, "preventive_checkup_parents": 0, "medical_expense_parents_senior": 0,
    "section_80cch": 0, "section_80cch_government": 0, "section_80qqb": 0, "section_80rrb": 0}
NOT_FOR_NON_RESIDENTS = {"section_80dd": "none", "section_80ddb": 0, "section_80u": "none", "section_80qqb": 0, "section_80rrb": 0}


def allowed_facts(t: Itr2Taxpayer, warnings: list) -> Itr2Taxpayer:
    """The taxpayer without the deductions their status or residence rules out."""
    barred = (NOT_FOR_FAMILIES if t.status == "huf" else {}) | ({} if t.is_resident else NOT_FOR_NON_RESIDENTS)
    claimed = [name for name, nothing in barred.items() if getattr(t.deductions, name) != nothing]
    if claimed:
        who = "a Hindu undivided family" if t.status == "huf" else "a non-resident"
        warnings.append(f"Not allowed for {who}: " + ", ".join(name.removeprefix("section_").upper() for name in claimed))
    change = {name: barred[name] for name in claimed}
    return t.model_copy(update={"deductions": t.deductions.model_copy(update=change)}) if change else t


def deductions(t: Itr2Taxpayer, regime: str, age: int, income: int, warnings: list) -> tuple[dict, int]:
    """(lines, royalty part). `income` is what is taxed at slab rates: nothing is allowed against income at special rates.
    The royalty part is what minimum tax adds back."""
    out = chapter_via_deductions(t, regime, age, income, warnings)
    royalty = {"80QQB": t.deductions.section_80qqb, "80RRB": t.deductions.section_80rrb}
    if regime == "new" or not any(royalty.values()):
        return out, 0
    if t.filing_date > to_date(RULES["due_date"]):
        warnings.append(f"80QQB and 80RRB not allowed: the return is after {in_words(RULES['due_date'])} (s.80AC). Only royalty that is income of a profession "
                        f"has until {in_words(RULES['due_date_profession'])}, and that needs ITR-3")
        return out, 0
    if sum(royalty.values()) > t.other_sources.other:  # VR 337
        warnings.append("80QQB and 80RRB are limited to the royalty in `other` income: include it there")
    allowed = {name: min(amount, RULES["deductions"]["royalty_cap"]) for name, amount in royalty.items() if amount}
    extra = min(sum(allowed.values()), t.other_sources.other, max(0, income - out["total_allowed"]))
    total = out.pop("total_allowed") + extra
    return {**out, **allowed, "total_allowed": total}, extra
