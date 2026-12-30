"""The list of facts a result rests on, for the user to approve. It shows each 'no' and zero, because the engine cannot tell an answer from a guess."""
import re
from collections.abc import Iterator
from datetime import date

from pydantic import BaseModel

from ..common import in_words
from .case import Ask, Case, rupees

GROUPS = ("other_sources", "deductions", "disclosures")  # listed field by field; other optional parts are one item each
WITH_NOS = ("salaries", "house_properties")  # entries whose zeros are listed too; for sales, the questions already cover them
ONLY_WITH = {"rent_months_80gg": "rent_paid_80gg", "home_loan": "section_80eea", "vacant_part_of_year": "expected_rent", "vehicle_loan_sanctioned_on": "section_80eeb",
             "retirement_pay": "exempt_allowances_both_regimes", "metro": "rent_paid", "dividend_by_period": "dividend",
             "interest_paid_to_earn_dividend": "dividend", "machinery_rent_expenses": "machinery_rent", "parents_senior": "section_80d_parents",
             "self_family_has_senior": "section_80d_self_family", "section_80ddb_patient_senior": "section_80ddb",
             "claim_royalties_despite_minimum_tax": "section_80qqb"}  # means nothing without the other field
ONE_ENTRY = {"salaries": "salary", "house_properties": "house", "sales": "sale", "crypto_sales": "crypto sale", "advance_tax": "advance tax payment",
             "self_assessment_tax": "self-assessment tax payment", "losses_brought_forward": "earlier loss", "businesses": "business", "professions": "profession",
             "goods_carriages": "goods carriage", "firms": "firm", "asset_blocks": "asset block", "unit_profits": "unit"}
NOT_AMOUNTS = ("rent_months_80gg", "rate_percent", "average_rate_at_purchase", "average_rate_at_sale", "buying_rate_at_sale")
CAPITALS = {"tds", "tcs", "hra", "nps", "ltcg", "esop", "da", "ifsc"}
PREFIXES = ("section_", "has_", "is_")
ASSUMED = " (assumed, not stated)"


def approval(_: Case) -> Iterator[Ask]:
    yield Ask("approve", "Please check the list in `facts`: what was entered, and what was taken as no, none or zero. Is all of it right?",
              "The tax is only as good as these facts, and a fact nobody mentioned looks the same as a 'no'", [])


def summary(case: Case) -> dict[str, list[str]]:
    """`entered`: every value. `taken_as_no_or_zero`: the rest, by group. Deductions not claimed are left out if the old regime cannot win."""
    entered, nothing = [], []
    for title, model in (("", case.t), ("This return", case.details)):
        if model is not None:
            _add(title, model, entered, nothing, no_nos=() if case.old_matters else ("deductions",))
    return {"entered": entered, "taken_as_no_or_zero": nothing}


def _add(title: str, model: BaseModel, entered: list, nothing: list, with_nos: bool = True, no_nos: tuple = ()) -> None:
    values, empty, parts = [], [], []
    for name in type(model).model_fields:
        value = getattr(model, name)
        if name == "confirmed" or name in ONLY_WITH and not getattr(model, ONLY_WITH[name], None) and not value:
            continue
        if name == "rent_months_80gg" and not model.rent_paid_80gg:
            continue
        if isinstance(value, BaseModel) and (name in GROUPS or value != type(model).model_fields[name].get_default(call_default_factory=True)):
            parts.append((_label(name), value, name not in no_nos))
        elif isinstance(value, list) and value and isinstance(value[0], BaseModel):
            parts += [(f"{ONE_ENTRY.get(name, _label(name))} {i}", v, name in WITH_NOS) for i, v in enumerate(value, 1)]
        elif isinstance(value, BaseModel) or value in (None, False, 0, "none") or value == []:
            empty.append(_label(name))
        else:
            values.append(f"{_label(name)} {_show(name, value)}{'' if name in model.model_fields_set else ASSUMED}")
    if values:
        entered.append(_sentence(title, values))
    if empty and with_nos:
        nothing.append(_sentence(title, empty))
    for label, value, nos in parts:
        _add(f"{title}: {label}" if title else label, value, entered, nothing, nos)


def _sentence(title: str, items: list[str]) -> str:
    text = f"{title}: {', '.join(items)}" if title else ", ".join(items)
    return text[0].upper() + text[1:]


def _label(name: str) -> str:
    for prefix in PREFIXES:
        name = name.removeprefix(prefix)
    return " ".join(w.upper() if w in CAPITALS or re.fullmatch(r"\d+[a-z]+\d*[a-z]*", w) else w for w in name.split("_"))


def _show(name: str, value) -> str:
    if value is True:
        return "yes"
    if isinstance(value, date):
        return in_words(value)
    if isinstance(value, int) and name not in NOT_AMOUNTS:
        return rupees(value) if value >= 0 else f"minus {rupees(-value)}"
    if isinstance(value, list):
        return " / ".join(_show(name, v) for v in value)
    return str(value).replace("_", " ")
