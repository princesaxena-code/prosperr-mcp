"""A figure can be changed in two places: where it was read (Check figures) and where the tax uses it (Tax). The latest change counts, and one that cannot change the tax says so."""
from typing import Any

from .build import covers, value_at

PARTS = ("salary_17_1", "perquisites_17_2", "profits_17_3")  # they add up to the gross salary in Form 16
NO_EFFECT = "Saved, but the tax is the same: this figure is only used as a check, or the tax goes by another document. To change what is taxed, go to Tax, Add or change a figure"
ROWS_DIFFER = "Saved here, but the tax still uses the list typed on the Tax screen, which has other entries than the documents. Change it there: Tax, Add or change a figure"


def with_gross(values: list, changed, before: int) -> bool:
    """A new amount for a part of the salary moves the gross salary of the same Form 16, if the parts added up to it."""
    own = {v.field: v for v in values if v.group == changed.group}
    gross = own.get("gross_salary")
    parts = [own[p] for p in PARTS if p in own]
    if changed.field not in PARTS or not gross:
        return False
    now = sum(_amount(v) for v in parts)
    if now - _amount(changed) + before != _amount(gross) or now == _amount(gross):
        return False
    gross.corrected = str(now) if str(now) != gross.value else None
    return True


def _amount(v) -> int:
    return int(v.corrected if v.corrected is not None else v.value)


def newest_first(edits: list, before: dict, after: dict) -> tuple[list, bool]:
    """The edits, with what just changed in the documents put over an older typed value. False if the typed list has other rows, so that the right one is not certain."""
    out, sure = [list(e) for e in edits], True
    for path in _changed(before, after):
        older = [e for e in out if covers(e[0], path)]
        if not older:
            continue
        top = path.partition("[")[0].partition(".")[0]
        typed = next((value for p, value in reversed(out) if p == top), None)
        if "[" in path and isinstance(typed, list) and len(typed) != len(after.get(top) or []):
            sure = False
            continue
        out = [e for e in out if e[0] != path] + [[path, value_at(after, path)]]
    return out, sure


def _changed(before: Any, after: Any, path: str = "") -> list[str]:
    """The places where two inputs differ. A list with another number of rows counts as one place."""
    if isinstance(before, dict) and isinstance(after, dict):
        return [x for k in dict.fromkeys([*before, *after]) for x in _changed(before.get(k), after.get(k), f"{path}.{k}" if path else k)]
    if isinstance(before, list) and isinstance(after, list) and len(before) == len(after):
        return [x for i, (a, b) in enumerate(zip(before, after), 1) for x in _changed(a, b, f"{path}[{i}]")]
    return [] if before == after else [path]


def sources(origins: dict, from_documents: dict, inputs: dict | None) -> dict:
    """Where each figure came from. One that was typed over says so."""
    if inputs is None:
        return origins
    return {k: v if value_at(from_documents, k) == value_at(inputs, k) else f"what was typed in, in place of {v}" for k, v in origins.items()}
