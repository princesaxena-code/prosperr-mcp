"""Chapter VI-A for ITR-2: the shared deductions, less those that a non-resident or a family cannot claim, plus royalties."""
from datetime import date
from fractions import Fraction
from typing import NamedTuple

from ..basis import on_portal
from ..business.units import new_employee_deduction, sez_deduction, unit_deductions
from ..common import RULES, in_words
from ..deductions import chapter_via_deductions
from ..models import CommonFacts
from .heads import Heads, half_of
from .models import Itr2Taxpayer

NOT_FOR_FAMILIES = {  # sections open to individuals only
    "section_80ccd1": 0, "section_80ccd1b": 0, "section_80e": 0, "section_80ee": 0, "section_80eea": 0, "section_80eeb": 0,
    "section_80u": "none", "section_80d_parents": 0, "preventive_checkup_parents": 0, "medical_expense_parents_senior": 0,
    "section_80cch": 0, "section_80cch_government": 0, "section_80qqb": 0, "section_80rrb": 0,
    "rent_paid_80gg": 0}  # s.80GG: "his own residence"; ITR-4 VR 231
NOT_FOR_NON_RESIDENTS = {"section_80dd": "none", "section_80ddb": 0, "section_80u": "none", "section_80qqb": 0, "section_80rrb": 0}


def without_barred_deductions(t: CommonFacts, family: bool, resident: bool, warnings: list, business_income: bool = False):
    """The taxpayer without the deductions that their status, residence or business income rules out."""
    barred = (NOT_FOR_FAMILIES if family else {}) | ({} if resident else NOT_FOR_NON_RESIDENTS)
    claimed = [name for name, nothing in barred.items() if getattr(t.deductions, name, nothing) != nothing]
    if claimed:
        who = "a Hindu undivided family" if family else "a non-resident"
        warnings.append(f"Not allowed for {who}: " + ", ".join("80GG" if name == "rent_paid_80gg" else name.removeprefix("section_").upper() for name in claimed))
    change = {name: barred[name] for name in claimed}
    if business_income and t.deductions.section_80gga:
        warnings.append("80GGA not allowed: it is not for anyone with business income (s.80GGA(3)). A donation for scientific research can be a business expense u/s 35")
        change["section_80gga"] = 0
    return t.model_copy(update={"deductions": t.deductions.model_copy(update=change)}) if change else t


def allowed_facts(t: Itr2Taxpayer, warnings: list) -> Itr2Taxpayer:
    return without_barred_deductions(t, t.status == "huf", t.is_resident, warnings, getattr(t, "earns_business_income", False))


def _royalties(t: Itr2Taxpayer, due: date, warnings: list) -> dict[str, int]:
    """80QQB and 80RRB"""
    royalty = {"80QQB": t.deductions.section_80qqb, "80RRB": t.deductions.section_80rrb}
    if not any(royalty.values()):
        return {}
    if t.filing_date > due:
        own = "" if hasattr(t, "businesses") else (f". Only royalty that is income of a profession has until {in_words(RULES['due_date_profession'])}, and that needs ITR-3")
        warnings.append(f"80QQB and 80RRB not allowed: the return is after {in_words(due)} (s.80AC){own}")
        return {}
    if sum(royalty.values()) > _royalty_income(t):  # VR 337
        warnings.append("80QQB and 80RRB are limited to the royalty in `other` income: include it there")
    return {name: min(_own_share(t, amount), RULES["deductions"]["royalty_cap"]) for name, amount in royalty.items() if amount}


def _own_share(t: Itr2Taxpayer, amount: int) -> int | Fraction:
    """s.5A: half of a couple's shared income is the spouse's, and s.80QQB(1) and 80RRB(1) allow only royalty that is in the taxpayer's own income."""
    return half_of(amount) if t.spouse_income_5a else amount


def _royalty_income(t: Itr2Taxpayer) -> int:
    return t.other_sources.other + getattr(t, "royalty_in_business_income", 0)


class _PortalLimits(NamedTuple):
    """Schedules VI-A and 10AA of the portal's ITR-3 give deductions on profits only from the profit of ordinary business that losses left, without
    presumptive income. By the Act the limit is the gross total income: s.80A(2), CIT v Reliance Energy (Supreme Court, 2021) for s.80-IA, and the
    Explanation to s.10AA(1)."""
    profit: int
    with_presumptive: int


def _portal_limits(heads: Heads, left: dict[str, int]) -> _PortalLimits:
    presumed = heads.business.lines["presumptive"]
    return _PortalLimits(max(0, left["business"] - sum(presumed[section] for section in ("44AD", "44ADA", "44AE"))), left["business"])


def deductions(t: Itr2Taxpayer, heads: Heads, regime: str, age: int, income: int, warnings: list, left: dict[str, int] | None = None) -> tuple[dict, int]:
    """(lines, part added back by minimum tax). `income` is what is taxed at slab rates: nothing is allowed against income at special rates.
    `left`: the income that losses left in each pool."""
    units, sez, on_time, interest_left, portal = {}, 0, t.filing_date <= heads.due_date, None, None
    if heads.filing:
        units = unit_deductions(t.unit_profits, regime, on_time, heads.due_date, warnings)
        if employees := new_employee_deduction(t, heads.filing.audited, on_time, heads.due_date, warnings):
            units["80JJAA"] = employees
        sez = sez_deduction(t.sez_units, regime, on_time, heads.due_date, warnings)
    if left and (heads.business or not on_portal()):  # the portal's ITR-2 gives 80TTA and 80TTB even on interest that losses have used up
        interest_left = min(max(0, heads.sources), left["other_heads"])
        if on_portal():
            portal = _portal_limits(heads, left)
            interest_left = interest_left if t.is_resident or age >= 60 else 0  # it gives a non-resident no 80TTA; s.80TTA(1) does
    out = chapter_via_deductions(t, regime, age, income, warnings, sum(units.values()), interest_left)
    royalties, added_back = _royalties(t, heads.due_date, warnings) if regime == "old" else {}, 0
    most = {"units": portal.profit if portal else income, "royalties": _own_share(t, _royalty_income(t)), "sez": income}
    for name, lines in (("units", units), ("royalties", royalties), ("sez", {"10AA": sez} if sez else {})):  # s.10AA comes last, from total income after Chapter VI-A
        room = max(0, portal.profit - added_back) if portal and name == "sez" else most[name]
        extra = min(sum(lines.values()), room, max(0, income - out["total_allowed"]))
        total = out.pop("total_allowed") + extra
        out, added_back = {**out, **lines, "total_allowed": total}, added_back + extra
        if portal and name == "sez":
            added_back += min(sez, portal.with_presumptive) - extra  # it adds back more than it deducted
    if heads.business and regime == "old":
        added_back += max(0, heads.business.added_for_minimum_tax)  # s.115JC(2)(iii): s.35AD less normal depreciation
    return out, added_back
