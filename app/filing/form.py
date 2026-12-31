"""The department's format for one form: what each place may hold, and whether a finished file fits it."""
import json
import re
from functools import lru_cache
from typing import NamedTuple

from jsonschema import Draft4Validator, ValidationError
from jsonschema.validators import extend

from ..config import ROOT

FILES = {("ITR-1", "2025-26"): "ITR-1_2026_Main_V1.1.json", ("ITR-2", "2025-26"): "ITR-2_2026_Main_V1.2.json",
         ("ITR-3", "2025-26"): "ITR-3_2026_Main_V1.1.json", ("ITR-4", "2025-26"): "ITR-4_2026_Main_V1.1.json"}


def _multiple_of(_, step: float, value, __):
    """The library's own check trips over fractions: it does not see 634.8333 as a multiple of 0.0001."""
    if isinstance(value, (int, float)) and abs(value / step - round(value / step)) > 1e-4:
        yield ValidationError(f"not a multiple of {step}")


Validator = extend(Draft4Validator, {"multipleOf": _multiple_of})


class Place(NamedTuple):
    kind: str  # amount, number, date, choice or text
    choices: dict[str, str]  # code: what it means
    pattern: str
    shortest: int
    longest: int | None
    least: float | None
    most: float | None


LEFT_OUT = ("SWCreatedBy", "JSONCreatedBy")  # who made the file: this app does not file returns


class Format:
    def __init__(self, form: str, schema: dict):
        made_by = schema["definitions"]["CreationInfo"]
        made_by["required"] = [x for x in made_by["required"] if x not in LEFT_OUT]
        self.root, self.schema, self.validator = form.replace("-", ""), schema, Validator(schema)

    def _node(self, node: dict) -> dict:
        while "$ref" in node:
            rest = {k: v for k, v in node.items() if k != "$ref"}
            node = {**self.schema["definitions"][node["$ref"].split("/")[-1]], **rest}
        return node

    def _at(self, path: str) -> dict:
        node = self.schema
        for name in ("ITR", self.root, *path.split(".")):
            node = self._node(node)
            node = self._node(node["items"]) if node.get("type") == "array" else node
            node = node["properties"][name]
        node = self._node(node)
        return self._node(node["items"]) if node.get("type") == "array" else node

    def place(self, path: str) -> Place:
        n = self._at(path)
        kind = "choice" if n.get("enum") else {"integer": "amount", "number": "number"}.get(n.get("type"), "text")
        pattern = n.get("pattern", "")
        if pattern == "Y|N":
            kind, n = "choice", {**n, "enum": ["Y", "N"], "description": "Y-Yes; N-No"}
        kind = "date" if pattern.startswith("([12]\\d{3}-") else kind
        return Place(kind, _meanings([str(x) for x in n.get("enum", [])], n.get("description") or ""), pattern, n.get("minLength", 0), n.get("maxLength"), n.get("minimum"), n.get("maximum"))

    def empty(self, path: str) -> dict:
        """The part at `path` with every compulsory amount at 0. Compulsory words and codes are left out: they have to be given."""
        return self._zeros(self._at(path))

    def _zeros(self, node: dict) -> dict:
        out = {}
        for name in node.get("required", []):
            n = self._node(node["properties"][name])
            if n.get("type") == "object":
                out[name] = self._zeros(n)
            elif n.get("type") in ("integer", "number") and "enum" not in n and "pattern" not in n:
                out[name] = 0
        return out

    def faults(self, file: dict) -> list[str]:
        """Where a file does not fit the format, without quoting what it holds: that may be the client's data."""
        return sorted({f"{'.'.join(str(p) for p in e.absolute_path if p not in ('ITR', self.root)) or 'The file'}: {_fault(e)}" for e in self.validator.iter_errors(file)})


def _fault(e) -> str:
    if e.validator == "required":
        return "missing " + ", ".join(repr(x) for x in e.validator_value if x not in e.instance)
    if e.validator == "additionalProperties":
        return "holds something the format does not have"
    return f"does not fit the rule '{e.validator}'" + (f" ({e.validator_value})" if e.validator in ("maximum", "minimum", "maxLength", "minLength") else "")


def _meanings(codes: list[str], text: str) -> dict[str, str]:
    """The format explains its codes in one long sentence, such as 'SE - Self; MI - Minor'."""
    found = {}
    for code in codes:
        if m := re.search(rf"(?:^|[;,|\s]){re.escape(code)}\s*[:\-.]\s*", text):
            found[code] = m
    starts = sorted(m.start() for m in found.values())
    out = {}
    for code in codes:
        if m := found.get(code):
            end = next((s for s in starts if s > m.start()), len(text))
            out[code] = text[m.end():end].strip(" ;,|\n") or code
        else:
            out[code] = code
    return out


@lru_cache
def format_of(form: str, income_year: str) -> Format | None:
    """None if the department has not published the format, or it is not built here."""
    name = FILES.get((form, income_year))
    return Format(form, json.loads((ROOT / "reference/cbdt/schemas" / name).read_text())) if name else None
