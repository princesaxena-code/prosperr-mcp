"""Mistakes put into the engine for a moment, to test the agent: its cases should notice each one. planted.py lists them."""
from collections.abc import Callable
from contextlib import nullcontext
from typing import NamedTuple

from .compare import Answer, run
from .rules import BY_ID
from .rules.base import in_this_year


class Mistake(NamedTuple):
    rule: str
    name: str
    change: Callable = nullcontext  # makes a context manager that breaks the engine
    facts: Callable[[dict], dict] = dict  # or: what the engine wrongly takes the case to be
    real: bool = False


def caught(m: Mistake, answer: Answer) -> bool:
    """Whether a case that agrees with the engine stops agreeing once the mistake is in."""
    before = run(BY_ID[m.rule], answer)
    with m.change():
        after = run(BY_ID[m.rule], answer.model_copy(update={"cases": [c.model_copy(update={"inputs": in_this_year(m.facts(c.inputs))}) for c in answer.cases]}))
    return any(b.agrees and not a.agrees for b, a in zip(before, after))
