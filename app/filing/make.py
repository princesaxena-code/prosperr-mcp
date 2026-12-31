"""Makes the return file for a case, or says exactly what still stands in the way."""
import json
from typing import NamedTuple

from pydantic import ValidationError

from prosperr.basis import as_on_portal
from prosperr.common import RULES
from prosperr.years import in_year

from ..engine import MODELS, compute
from . import itr1, itr2, itr3, itr4
from .checks import wrong_sums
from .dates import with_dates
from .form import format_of
from .needs import Needs, tidy
from .portal import Portal

BUILDERS = {"ITR-1": itr1.build, "ITR-2": itr2.build, "ITR-3": itr3.build, "ITR-4": itr4.build}


class Made(NamedTuple):
    file: dict  # what is known so far; never sent for filing unless `ready`
    ready: bool
    missing: list[dict]  # details the user can type
    given: list[dict]  # details already typed
    case: list[str]  # to put right in the case itself
    cannot: list[str]  # not built yet, or not possible
    notes: list[str]  # to know, not to put right
    faults: list[str]  # where a file with nothing missing still breaks the department's format or sums


def make(form: str, inputs: dict, regime: str, prefilled: dict | None, typed: dict[str, str], final: bool) -> Made:
    """The figures are worked out as the portal does, since it refuses a file with others. Where the Act gives another total, the result's own warning says so."""
    year = inputs.get("income_year", "2025-26")
    rules = format_of(form, year)
    if not rules or form not in BUILDERS:
        return Made({}, False, [], [], [], [f"The department has not published the format of {form} for this year yet, or it is not built here"], [], [])
    n, portal = Needs(rules, typed), Portal(prefilled or {})
    inputs = with_dates(n, json.loads(json.dumps(inputs, default=str)))
    with in_year(year), as_on_portal():
        inputs = _portal_rounding(inputs, portal)
        result = compute(form, inputs).get(f"{regime}_regime")
        due = (result or {}).get("due_date", RULES["due_date"])
        if not result or "refund" not in result:
            return Made({}, False, [], [], ["This regime has no result. See the Tax screen"], [], [], [])
        try:
            built = BUILDERS[form](n, portal, MODELS[form](**inputs), inputs, result, regime)
        except ValidationError:
            return Made({}, False, [], [], ["The figures of the case do not pass the engine's checks"], [], [], [])
    if regime == "old" and str(inputs["filing_date"]) > due:
        n.cannot.append("The old regime cannot be chosen in a return filed after the due date (portal rule 21)")
    elif not result["usable"]:
        n.cannot += result["issues"]
    n.cannot += _worked_out_by_the_engine(MODELS[form](**inputs))
    if not final:
        n.case.insert(0, "The result is still a draft. Answer the questions on the Checklist first")
    file = tidy({"ITR": {rules.root: built}})
    clear = not (n.case or n.cannot or [m for m in n.missing if not m["optional"]])
    faults = rules.faults(file) + wrong_sums(form, file["ITR"][rules.root], result) if clear else []
    return Made(file, clear and not faults, n.missing, n.given, list(dict.fromkeys(n.case)), list(dict.fromkeys(n.cannot)), [*dict.fromkeys(n.notes), *_notes(form, inputs, year, regime, result)], faults)


def _worked_out_by_the_engine(t) -> list[str]:
    """Facts the engine turns into other figures. The file is built from the facts as entered, so it would not show those figures."""
    return [words for there, words in (
        (any(s.retirement_benefits for s in t.salaries), "Retirement payments entered as received: enter their exempt parts from the result in retirement_pay"),
        (bool(t.employer_funds), "Employers' contributions above Rs 7.5 lakh"), (bool(t.late_salary), "Relief u/s 89 worked out by the engine: enter it in relief_section_89"),
        (any(h.expected_rent or h.interest_before_completion for h in t.house_properties), "Expected rent, or interest from before a house was ready: enter the final figures"),
        (any(s.given_to_firm for s in getattr(t, "sales", [])), "An asset given to a firm")) if there]


def _portal_rounding(inputs: dict, p: Portal) -> dict:
    """The portal rounds the tax of each deductor to a rupee, so its total can be a few rupees off the case. The file has to carry the portal's."""
    rows = [x["tax"] for part in (p.salary_tds, p.other_tds, p.buyer_tds, p.tcs) for x in part]
    claimed = inputs.get("tds_tcs") or 0
    return {**inputs, "tds_tcs": sum(rows)} if rows and 0 < abs(sum(rows) - claimed) <= len(rows) else inputs


def _notes(form: str, inputs: dict, year: str, regime: str, filed: dict) -> list[str]:
    """Where the file differs from the computation sheet, which follows the Act."""
    with in_year(year):
        act = compute(form, inputs)[f"{regime}_regime"]
    names = (("total_liability", "Tax, interest and fee"), ("tax_payable", "Tax to pay"), ("refund", "Refund"))
    return [f"{words}: Rs {filed[k]} in this file, as the portal works it out. The computation sheet has Rs {act[k]}, by the Act" for k, words in names if filed[k] != act[k]]
