"""The engine's input: documents first, then answers, then what the user typed."""
import copy
import re
from functools import lru_cache
from typing import Any

from ..engine import MODELS

ITR1_FLAGS = {"has_foreign_assets_or_income": "foreign", "is_company_director": "director", "held_unlisted_shares": "unlisted",
              "has_business_income": "business", "has_brought_forward_loss": "losses", "has_lottery_or_other_special_rate_income": "special"}
ITR4_FLAGS = {"has_other_business": "other_business", "has_foreign_tax_relief": "foreign", "has_deferred_esop_tax": "rare"}


def build(form: str, from_documents: dict, answers: dict, edits: list) -> dict:
    out = copy.deepcopy(from_documents)
    for name in ("date_of_birth", "filing_date"):
        if answers.get(name):
            out[name] = answers[name]
    if "farm" in answers:
        out["agricultural_income"] = answers["farm"]
    if form in ("ITR-1", "ITR-4"):
        out.pop("sales", None)  # these forms have only the total gain, which the user gives
        flags = ITR1_FLAGS if form == "ITR-1" else {k: v for k, v in ITR1_FLAGS.items() if k != "has_business_income"} | ITR4_FLAGS
        out |= {field: bool(answers[q]) for field, q in flags.items() if q in answers}
        if "residence" in answers:
            out["resident_ordinarily"] = answers["residence"] == "resident"
        if "rare" in answers:
            out |= {"has_section_5a_or_89a_income": bool(answers["rare"]), "has_tds_194n_or_deferred_esop_tax": bool(answers["rare"]),
                    "has_income_with_tds_in_another_name": bool(answers["rare"])}
        if "sold" in answers and "crypto" in answers:
            out["has_other_capital_gains_or_losses"] = answers["sold"] == "other" or bool(answers["crypto"])
            out["ltcg_112a"] = answers.get("gain_112a", 0) if answers["sold"] == "only_112a" else 0
    else:
        if "residence" in answers:
            out["residence"] = answers["residence"]
        if form == "ITR-2" and "business" in answers:
            out["has_business_income"] = bool(answers["business"] or answers.get("fno"))
        names = {"director_in_company": "director", "held_unlisted_shares": "unlisted", "has_foreign_assets": "foreign"}
        out["disclosures"] = {field: bool(answers[q]) for field, q in names.items() if q in answers}
        for field, question, no in (("sales", "sold", "none"), ("crypto_sales", "crypto", False), ("losses_brought_forward", "losses", False)):
            if answers.get(question, "?") == no:
                out[field] = []
    for path, value in edits:
        if known(form, path):
            put(out, path, copy.deepcopy(value))  # a later edit inside it must not change the saved one
    return out


def _steps(path: str) -> list[str | int]:
    """salaries[1].rent_paid gives salaries, 0, rent_paid: entries are counted from 1, as in the engine's questions."""
    return [int(x) - 1 if x.isdigit() else x for x in re.findall(r"[a-z_0-9]*[a-z_][a-z_0-9]*|(?<=\[)\d+(?=\])", path)]


def put(target: dict, path: str, value: Any) -> None:
    steps = _steps(path)
    here: Any = target
    for step, following in zip(steps, steps[1:]):
        if isinstance(step, int):
            if step >= len(here):
                return  # the entry was removed since
            here = here[step]
        else:
            here = here.setdefault(step, [] if isinstance(following, int) else {})
    last = steps[-1]
    if isinstance(last, int):
        if last < len(here):
            here[last] = value
    else:
        here[last] = value


def value_at(target: Any, path: str) -> Any:
    """What stands at a path such as salaries[1].rent_paid, or None."""
    for step in _steps(path):
        if isinstance(step, int):
            target = target[step] if isinstance(target, list) and step < len(target) else None
        else:
            target = target.get(step) if isinstance(target, dict) else None
    return target


def covers(edited: str, path: str) -> bool:
    """Whether a typed value at `edited` decides what stands at `path`."""
    return edited == path or path.startswith((f"{edited}.", f"{edited}["))


@lru_cache
def _schema(form: str) -> dict:
    return MODELS[form].model_json_schema()


def field_of(form: str, path: str) -> dict | None:
    """The JSON schema of one input, from the engine's own model."""
    schema = _schema(form)
    here = schema
    for step in _steps(path):
        here = _plain(schema, here)
        here = here.get("items") if isinstance(step, int) else (here.get("properties") or {}).get(step)
        if here is None:
            return None
    return _plain(schema, here)


def known(form: str, path: str) -> bool:
    return field_of(form, path) is not None


def can_be_none(form: str, path: str) -> bool:
    try:
        none_value(form, path)
    except ValueError:
        return False
    return True


def _plain(schema: dict, node: dict) -> dict:
    """Follows a reference, and turns the "or empty" half of an optional field into `can_be_empty`."""
    more = {k: v for k, v in node.items() if k not in ("$ref", "anyOf")}
    if "anyOf" in node:
        more["can_be_empty"] = any(x.get("type") == "null" for x in node["anyOf"])
        node = next(x for x in node["anyOf"] if x.get("type") != "null")
    if "$ref" in node:
        node = schema["$defs"][node["$ref"].rsplit("/", 1)[-1]]
    return {**node, **more}


def none_value(form: str, path: str) -> Any:
    """What "none" means for a field: 0, no, empty or an empty list. Raises ValueError where there is no such answer."""
    field = field_of(form, path) or {}
    if path.endswith("basic_plus_da"):  # everyone with a salary has a basic pay
        raise ValueError(f"{path} needs an answer")
    if field.get("can_be_empty"):
        return None
    kind = field.get("type")
    if "none" in field.get("enum", []):
        return "none"
    if kind in ("integer", "number"):
        return 0
    if kind == "boolean":
        return False
    if kind == "array":
        return []
    if kind == "object" and not field.get("required") and not path.endswith("]"):  # a group where nothing applies, but never a whole row of a list
        return {}
    raise ValueError(f"{path} needs an answer")
