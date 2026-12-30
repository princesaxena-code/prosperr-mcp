"""What still has to be asked before a result can be relied on.

`questions` are facts nobody gave that can change the tax or the form. `doubts` are figures that were given but look wrong. Once both are
settled, one last question asks the user to approve `facts`, the list of everything the tax rests on. Nothing here changes the computation.
A fact counts as given if it is in the input, even as 0, False or an empty list."""
from . import business, doubts, facts, foreign, new_assets, old_regime, repeats, returns, sales
from .case import Ask, Case
from .summary import approval, summary


def review(result: dict, t, details=None) -> dict:
    """`result` with `final`, `questions`, `doubts` and `facts` in front. `details` is the RevisedReturn, SpecialReturn or UpdatedReturn."""
    case = Case(t, result, details)
    questions = _open(case, facts.questions, old_regime.questions, sales.questions, returns.questions, business.questions)
    doubtful = _open(case, doubts.doubts, repeats.doubts, sales.doubts, new_assets.doubts, foreign.doubts, business.doubts)
    settled = bool(result["eligible"]) and not questions and not doubtful
    if settled:
        questions = _open(case, approval)
    return {"final": settled and not questions, "questions": questions, "doubts": doubtful, **({"facts": summary(case)} if settled else {}), **result}


def _open(case: Case, *sources) -> list[dict]:
    """The asks not yet confirmed by the user. An id ends in a mark of the figures it is about, so a confirmation ends when they change."""
    if not case.regimes:  # refused before anything was computed: the reason in `issues` comes first
        return []
    asks: list[Ask] = []
    for ask in (ask for source in sources for ask in source(case)):
        full = ask._replace(id=f"{ask.id}-{case.mark(ask.fields)}")
        if full.id in case.t.confirmed:
            continue
        if any(old.rpartition("-")[0] == ask.id for old in case.t.confirmed):
            full = full._replace(why=f"This was confirmed before, but the figures have changed since. {ask.why}")
        asks.append(full)
    return [ask._asdict() for ask in asks]
