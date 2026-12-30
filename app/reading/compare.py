"""Puts the two readings side by side. A figure is `agreed` only if both readers saw the same amount and the document's own sums hold."""
from typing import NamedTuple

from ..readers.found import Check, Extract, Found


class Compared(NamedTuple):
    found: Found
    status: str  # agreed, exact, check
    readings: dict
    note: str


def compare(extracts: dict[str, Extract]) -> tuple[list[Compared], list[Check]]:
    """`extracts` by reader name, the main one first. With one reader, the document's own sums decide."""
    main = next(iter(extracts))
    by_reader = {name: {f.key: f for f in e.found} for name, e in extracts.items()}
    for name in list(extracts)[1:]:
        by_reader[name], renamed = _aligned(by_reader[main], by_reader[name])
        extracts = extracts | {name: extracts[name]._replace(checks=[_renamed(c, renamed) for c in extracts[name].checks])}
    keys = list(dict.fromkeys(f.key for found in by_reader.values() for f in found.values()))
    checks = _merge_checks(extracts)
    out = []
    for key in keys:
        seen = {name: found[key].value for name, found in by_reader.items() if key in found}
        found = by_reader[main].get(key) or next(f[key] for f in by_reader.values() if key in f)
        failed = [c.text for c in checks if not c.passed and found.field in c.fields and (c.group is None or found.group.startswith(c.group))]
        passed = [c for c in checks if c.passed and found.field in c.fields and (c.group is None or found.group.startswith(c.group))]
        notes = [found.note] if found.note else []
        if len(set(seen.values())) > 1:
            notes.insert(0, "The two readers saw different amounts")
        elif len(extracts) > 1 and len(seen) == 1:
            notes.insert(0, f"Only {next(iter(seen))} found this")
        notes += [f"Does not hold: {text}" for text in failed]
        if not notes:
            status = "agreed" if len(seen) > 1 else "exact" if main == "text file" and passed or main == "portal file" else "check"
            if status == "check":
                notes = ["Read once, with nothing to compare it to"]
        else:
            status = "check"
        out.append(Compared(found, status, seen, ". ".join(notes)))
    return out, checks


def _aligned(main: dict, other: dict) -> tuple[dict, dict]:
    """The other reader's figures under the main reader's names, and which name became which. A bank's name can come out broken, so a
    figure whose name has no partner is matched by its field and amount, or by being the only one of its field left on both sides."""
    out, renamed = {k: f for k, f in other.items() if k in main}, {}
    for key, f in other.items():
        if key in main:
            continue
        free = [k for k in main if k[0] == f.field and k not in out]
        alone = len(free) == 1 and sum(k[0] == f.field and k not in main for k in other) == 1
        twin = next((k for k in free if main[k].value == f.value), free[0] if alone else None)
        out[twin or key] = f._replace(group=twin[1]) if twin else f
        if twin:
            renamed[key] = twin
    return out, renamed


def _renamed(check: Check, renamed: dict) -> Check:
    """A sum about one figure follows that figure to its new name."""
    twin = renamed.get((check.fields[0], check.group)) if len(check.fields) == 1 else None
    return check._replace(group=twin[1]) if twin else check


def _merge_checks(extracts: dict[str, Extract]) -> list[Check]:
    """A sum holds if it held for any reader: the other one's slip shows up as a difference anyway. Within one reader it must hold
    each time, as two sections can have the same name."""
    merged: dict[tuple, Check] = {}
    for e in extracts.values():
        mine: dict[tuple, Check] = {}
        for c in e.checks:
            key = (c.fields if len(c.fields) == 1 and c.group else c.text, c.group)  # the label in the text can come out broken
            if key not in mine or mine[key].passed:
                mine[key] = c
        for key, c in mine.items():
            if key not in merged or not merged[key].passed:
                merged[key] = c if c.passed or key not in merged else merged[key]
    return list(merged.values())
