"""One person has one Form 26AS and one AIS for a year. A second file of the same kind is another copy, such as the PDF and the text file, so only one counts."""
from collections import defaultdict

from .money import rupees

ONE_A_YEAR = {"form26as": "Form 26AS", "ais": "AIS"}
TOLERANCE = 10


def one_copy_of_each(values: list, note) -> list:
    """The copy with the most in it, as a later download only adds to an earlier one. `note` is told if two copies differ."""
    dropped = set()
    for kind, name in ONE_A_YEAR.items():
        copies: dict[str, list] = defaultdict(list)
        for v in values:
            if v.document == kind:
                copies[v.file].append(v)
        if len(copies) < 2:
            continue
        totals = {file: _totals(kind, own) for file, own in copies.items()}
        used = max(totals, key=lambda file: sum(totals[file].values()))
        dropped |= {(kind, file) for file in copies if file != used}
        if different := next((k for file in copies for k in sorted({*totals[used], *totals[file]}) if abs(totals[used][k] - totals[file][k]) > TOLERANCE), None):
            figures = " and ".join(rupees(totals[file][different]) for file in copies)
            note("mismatch", f"{len(copies)} copies of the {name} were added and they differ: {different} is {figures}. The fullest one was used. Remove the older one")
        else:
            note("info", f"{len(copies)} copies of the {name} were added. They agree, and only one was counted")
    return [v for v in values if (v.document, v.file) not in dropped]


def _totals(kind: str, values: list) -> dict[str, int]:
    """Names are spelled differently in the PDF and the data file, so the AIS is compared by the kind of income."""
    out: dict[str, int] = defaultdict(int)
    for v in values:
        if isinstance(v.value, int):
            out[f"{v.field.replace('_', ' ')} of {v.group}" if kind == "form26as" else v.field] += v.value
    return out
