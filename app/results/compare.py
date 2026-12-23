"""Our lines against Winman's. A line that was not entered is reported as such, never as matched."""
from .lines import LABELS, LINES

ROUNDING = 10


def compare(ours: dict[str, int], winman: dict[str, int]) -> dict:
    if unknown := sorted(set(winman) - set(LABELS)):
        raise ValueError(f"Unknown lines: {', '.join(unknown)}")
    rows = []
    for name, label, part in LINES:
        if name not in ours and name not in winman:
            continue
        a, b = ours.get(name), winman.get(name)
        if b is None:
            state = "not_entered"
        elif a is None:
            state = "different"
        else:
            state = "matched" if a == b else "rounding" if abs(a - b) <= ROUNDING else "different"
        rows.append({"line": name, "label": label, "part": part, "ours": a, "winman": b, "difference": None if a is None or b is None else a - b, "state": state})
    entered = [r for r in rows if r["state"] != "not_entered"]
    first = next((r["line"] for r in entered if r["state"] == "different"), None)
    state = "nothing_entered" if not entered else "different" if first else "partly_matched" if "net_tax" not in winman else "matched"
    return {"state": state, "first_difference": first, "rows": rows, "entered": len(entered), "not_entered": len(rows) - len(entered)}
