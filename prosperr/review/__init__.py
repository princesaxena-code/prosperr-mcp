"""What still has to be asked before a result can be relied on.

`questions` are facts nobody gave that can change the tax or the form. `doubts` are figures that were given but look wrong.
Neither changes the computation. A fact counts as given if it is in the input, even as 0, False or an empty list."""
from . import doubts, facts, returns, sales
from .case import Ask, Case


def review(result: dict, t, details=None) -> dict:
    """`result` with `final`, `questions` and `doubts` in front. `details` is the RevisedReturn, SpecialReturn or UpdatedReturn."""
    case = Case(t, result, details)
    questions = _open(case, facts.questions, sales.questions, returns.questions)
    doubtful = _open(case, doubts.doubts, sales.doubts)
    final = bool(result["eligible"]) and not questions and not doubtful
    return {"final": final, "questions": questions, "doubts": doubtful, **result}


def _open(case: Case, *sources) -> list[dict]:
    """The asks not yet confirmed by the user."""
    if not case.regimes:  # refused before anything was computed: the reason in `issues` comes first
        return []
    asks: list[Ask] = [ask for source in sources for ask in source(case)]
    return [ask._asdict() for ask in asks if ask.id not in case.t.confirmed]
