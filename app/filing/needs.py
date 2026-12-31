"""Collects what the return file still needs. Every builder asks through this, so that nothing is guessed."""
import re
from datetime import date

from .form import Format, Place


class Needs:
    def __init__(self, form: Format, typed: dict[str, str]):
        self.form, self.typed = form, typed
        self.missing: list[dict] = []  # the user can type these
        self.given: list[dict] = []  # what the user typed and the file uses, so that the screen can show it again
        self.case: list[str] = []  # figures to correct or add in the case itself
        self.cannot: list[str] = []  # what this app cannot put in a return file yet
        self.notes: list[str] = []  # to know, not to put right

    def ask(self, key: str, label: str, at: str = "", have=None, hint=None, group: str = "", choices: dict[str, str] | None = None, optional: bool = False, kind: str = "text", within: tuple[str, str] | None = None):
        """The value for one place in the file, or None and a question. `have` is known for certain; `hint` only fills the box for the user to check."""
        place = self.form.place(at) if at else Place("choice" if choices else kind, choices or {}, "", 1, 125, 0 if kind == "amount" else None, None)
        if choices:
            place = place._replace(kind="choice", choices=choices)
        typed = str(self.typed.get(key, "")).strip()
        problem = ""
        question = {"key": key, "label": label, "group": group, "kind": place.kind, "choices": place.choices, "typed": typed}
        for given in (typed, "" if have is None else str(have).strip()):
            if given:
                value, wrong = _read(given, place)
                if within and not wrong and not within[0] <= value <= within[1]:
                    wrong = f"It must be from {within[0]} to {within[1]}"
                if not wrong:
                    if given == typed:
                        self.given.append({**question, "hint": "", "problem": "", "optional": optional})
                    return value
                problem = problem or wrong
        self.missing.append({**question, "hint": "" if hint is None else str(hint), "problem": problem, "optional": optional and not problem})
        return None

    def rows(self, key: str, label: str, total: int, group: str, least: int = 1) -> list[tuple[str, int | None]]:
        """(key of the row, its amount) for a total that the file wants row by row. The user says how many rows there are; the last takes what is left."""
        count = self.count(f"{key}.count", f"{label}: how many?", group, least, 1 if least else None)
        if not count:
            return []
        out, left = [], total
        for i in range(count - 1):
            amount = self.ask(f"{key}.{i}.amount", f"{label} {i + 1}: amount", group=group, kind="amount")
            left -= amount or 0
            out.append((f"{key}.{i}", amount))
        if count > 1 and left <= 0 and all(a is not None for _, a in out):
            self.case.append(f"{label}: the amounts add up to more than the total of Rs {total} in the case")
        return [*out, (f"{key}.{count - 1}", left if all(a is not None for _, a in out) else None)]

    def count(self, key: str, label: str, group: str, least: int = 0, start: int | None = None) -> int:
        """How many rows. `start` is used until the user says otherwise; without one it is a question."""
        typed = _whole(self.typed.get(key, ""))
        question = {"key": key, "label": label, "group": group, "kind": "count", "choices": {}, "hint": "" if start is None else str(start), "typed": str(self.typed.get(key, "")).strip()}
        if typed is not None and least <= typed <= 50:
            self.given.append({**question, "problem": "", "optional": start is not None})
            return typed
        wrong = f"Enter a number from {least} to 50" if question["typed"] else ""
        self.missing.append({**question, "problem": wrong, "optional": start is not None and not wrong})
        return start or 0


def _whole(text) -> int | None:
    text = re.sub(r"[₹,\s]", "", str(text))
    return int(text) if re.fullmatch(r"-?\d{1,15}", text) else None


def _read(given: str, place: Place) -> tuple[object, str]:
    """(value, what is wrong with it)"""
    if place.kind == "choice":
        return (given, "") if given in place.choices else (None, "Choose one from the list")
    if place.kind == "date":
        try:
            return date.fromisoformat(given[:10]).isoformat(), ""
        except ValueError:
            return None, "Enter a date"
    if place.kind in ("amount", "number"):
        try:
            value = _whole(given) if place.kind == "amount" else float(given)
        except ValueError:
            value = None
        if value is None:
            return None, "Enter a number"
        if place.pattern and not re.fullmatch(place.pattern, str(value)):
            return None, "This number does not have the right form"
        low, high = place.least is not None and value < place.least, place.most is not None and value > place.most
        return (None, f"It must be {'at least' if low else 'at most'} {place.least if low else place.most:g}") if low or high else (value, "")
    if place.longest and len(given) > place.longest:
        return None, f"It can have at most {place.longest} characters"
    if len(given) < place.shortest or place.pattern and not re.fullmatch(place.pattern, given):
        return None, "This does not have the form the portal expects"
    return given, ""


def tidy(x):
    """Leaves out what was not given, and anything that is empty because of it."""
    if isinstance(x, dict):
        out = {k: tidy(v) for k, v in x.items()}
        return {k: v for k, v in out.items() if v is not None and v != {} and v != []}
    if isinstance(x, list):
        return [y for y in (tidy(v) for v in x) if y is not None and y != {}]
    return x


def put(base: dict, more: dict) -> dict:
    """`more` written over `base`, level by level."""
    out = dict(base)
    for k, v in more.items():
        out[k] = put(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out
