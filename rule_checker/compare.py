"""Holds the agent's answers against the law's text and our engine. Plain code: no AI decides whether something matches."""
import json
import re
from functools import lru_cache
from pathlib import Path
from typing import Any, Literal, NamedTuple

from pydantic import BaseModel, ConfigDict, Field

from prosperr.years import current_year

from .rules import Rule
from .workspace import LAW, REFERENCE

FEWEST_CASES = 5


class Quote(BaseModel):
    file: str
    text: str = Field(min_length=20)


class Case(BaseModel):
    inputs: dict[str, Any]
    expected: bool | int | str
    why: str


class Answer(BaseModel):
    model_config = ConfigDict(extra="forbid")
    id: str
    status: Literal["clear", "unclear"]
    rule: str
    quotes: list[Quote]
    cases: list[Case]
    notes: list[str] = []


class Outcome(NamedTuple):
    case: Case
    ours: Any  # None if the engine did not take the case
    problem: str
    agrees: bool


class Verdict(NamedTuple):
    rule: Rule
    answer: Answer
    word: str  # matches, does not match, unclear
    outcomes: list[Outcome]
    not_found: list[Quote]


def read(folder: Path, rule: Rule) -> Answer:
    answer = Answer.model_validate(json.loads((folder / f"{rule.id}.json").read_text()))
    if answer.id != rule.id:
        raise ValueError(f"{rule.id}.json answers {answer.id}")
    return answer


def _flat(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


@lru_cache
def _flat_file(name: str) -> str:
    return _flat((REFERENCE / name).read_text())


def in_the_law(q: Quote) -> bool:
    """Whether the words are in the file, whatever the line breaks. Only the files the agent was given count."""
    return q.file in LAW[current_year()] and _flat(q.text) in _flat_file(q.file)


def same(expected, ours) -> bool:
    """Amounts may differ by a rupee, as the law seldom says how to round on the way."""
    if type(expected) is int and type(ours) is int:
        return abs(expected - ours) <= 1
    return type(expected) is type(ours) and expected == ours


def run(rule: Rule, answer: Answer) -> list[Outcome]:
    out = []
    for case in answer.cases:
        try:
            ours, problem = rule.run(**case.inputs), ""
        except Exception as e:  # whatever goes wrong, the case was not checked, and the report must say so
            ours, problem = None, f"{type(e).__name__}: {e}"[:300]
        out.append(Outcome(case, ours, problem, not problem and same(case.expected, ours)))
    return out


def judge(rule: Rule, answer: Answer) -> Verdict:
    outcomes, not_found = run(rule, answer), [q for q in answer.quotes if not in_the_law(q)]
    if any(not o.agrees and not o.problem for o in outcomes):
        word = "does not match"
    elif answer.status == "unclear" or not_found or not answer.quotes or any(o.problem for o in outcomes) or len(outcomes) < FEWEST_CASES:
        word = "unclear"
    else:
        word = "matches"
    return Verdict(rule, answer, word, outcomes, not_found)
