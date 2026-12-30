"""Messages of a year under the 2025 Act must not name sections of the 1961 Act."""
import ast
import re
from pathlib import Path

import pytest

from prosperr.sections import DEDUCTIONS, SECTIONS, cite
from prosperr.years import in_year

ROOT = Path(__file__).parents[1]
# Read by a program and not a person, or only shown for 2025-26
NOT_SHOWN = {"prosperr/sections.py", "prosperr/act_differences.py", "app/readers/form16.py", "app/readers/form26as.py", "app/readers/ais.py", "app/readers/ais_sales.py", "app/readers/prefill.py"}
OLD = re.compile(r"\b\d{1,3}(?:-I|[A-Z]{1,4})\b(?:\(\w+\))*")  # only the 1961 Act has letters in its section numbers


def _texts():
    for path in [*sorted((ROOT / "prosperr").rglob("*.py")), *sorted((ROOT / "app").rglob("*.py"))]:
        name = str(path.relative_to(ROOT))
        if name in NOT_SHOWN or name.startswith("app/filing/"):  # the return file exists for 2025-26 only
            continue
        tree = ast.parse(path.read_text())
        code = {id(n.body[0].value) for n in ast.walk(tree) if isinstance(n, (ast.Module, ast.ClassDef, ast.FunctionDef)) and n.body and isinstance(n.body[0], ast.Expr)}
        for n in ast.walk(tree):
            if isinstance(n, ast.Constant) and isinstance(n.value, str) and " " in n.value.strip() and id(n) not in code:
                yield f"{name}:{n.lineno}", n.value


def test_no_old_section_is_left():
    left = []  # Schedules III and VI are of the new Act, Schedule 5A is a part of the return form, and s.46A is named for 2025-26
    with in_year("2026-27"):
        for where, text in _texts():
            shown = re.sub(r"\(earlier [^)]*\)+|, earlier [^)]*\)|\b(?:54|54B|54EC|54F|115\w+): |special_section \w+|Schedule 5A|Schedule (?:III|VI), no. \d+[A-Z]|\(s\.46A\)", "", cite(text))
            left += [(where, x, text[:80]) for x in OLD.findall(shown)]
    assert not left, left


def test_nothing_changes_for_the_1961_act():
    assert all(cite(text) == text for _, text in _texts())


def test_every_new_section_is_in_the_new_act():
    act = (ROOT / "reference/law/income_tax_act_2025.txt").read_text()
    for new in {re.match(r"\d+", x)[0] for x in [*SECTIONS.values(), *DEDUCTIONS.values()]}:
        assert re.search(rf"^\s*\[?{new}\.\s", act, re.M), new


@pytest.mark.parametrize("old, new", [
    ("Interest u/s 234A, 234B and 234C", "Interest u/s 423, 424 and 425"), ("Rebate u/s 87A", "Rebate u/s 156"), ("80D is limited", "s.126 (earlier 80D) is limited"),
    ("extra tax (s.69(2) of the new Act)", "extra tax (s.69(2) of the new Act)"), ("a gain (s.45 and 48)", "a gain (s.67 and 72)"), ("The Form 16 and 26AS differ", "The Form 130 and Form 168 differ")])
def test_wording(old, new):
    with in_year("2026-27"):
        assert cite(old) == new
