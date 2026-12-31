"""The state of a case: what is known, what is still open, the form and the tax. Worked out fresh each time, never stored half-done."""
import copy
import json

from pydantic import ValidationError
from sqlalchemy.orm import Session

from prosperr.common import year_in_words

from ..db import FormCheck, Run, TaxCase
from ..engine import cite, compute, in_words_of_the_act, in_year, version
from ..intake import business
from ..intake import questions as q
from ..intake.build import build, can_be_none, field_of
from ..intake.corrections import sources
from ..intake.form_choice import choose
from ..intake.merge import Merged, Value, merge
from ..logs.record import write
from ..results.explain import explain
from ..results.lines import lines


def merged(case: TaxCase) -> Merged:
    values = []
    for d in case.documents:
        if d.status == "done":
            for v in d.values:
                if v.confirmed:
                    text = v.corrected if v.corrected is not None else v.value
                    values.append(Value(d.kind, d.source, v.field, v.group, int(text) if v.kind == "amount" else text, str(d.id)))
    return merge(values)


def unconfirmed(case: TaxCase) -> int:
    return sum(not v.confirmed for d in case.documents if d.status == "done" for v in d.values)


def answers_of(case: TaxCase, found: Merged | None = None) -> dict:
    out = {a.question: a.value["value"] for a in case.answers}
    born = (found or merged(case)).inputs.get("date_of_birth")
    if born and "date_of_birth" not in out:
        out["date_of_birth"] = born
    return out


def work(case: TaxCase) -> dict:
    """The case by the rules of its own year, and no other."""
    with in_year(case.income_year):
        state = _work(case)
        return {**state, **{k: in_words_of_the_act(state[k]) for k in ("questions", "errors", "form")}}


def _work(case: TaxCase) -> dict:
    found = merged(case)
    answers = answers_of(case, found)
    open_questions = q.unanswered(answers, found.signals)
    left = unconfirmed(case)
    # Documents can only be held against each other once all their figures are in.
    state = {"notes": [] if left else found.notes, "origins": found.origins, "answers": answers, "to_confirm": left,
             "questions": [_question(x, found, answers) for x in q.asked(answers, found.signals)], "open_questions": open_questions, "form": None, "result": None, "errors": [],
             "sales_missing": q.sales_missing(answers, found.signals)}
    if open_questions:
        return state
    choice = choose(answers)
    inputs, result, errors = _compute(choice.form, found.inputs, answers, case)
    if result and not result["eligible"] and (why := _needs_longer_form(choice.form, result)):
        choice = choose(answers, why)
        inputs, result, errors = _compute(choice.form, found.inputs, answers, case)
    state["errors"] = errors
    state["form"] = choice._asdict()
    state["inputs"] = inputs
    state["origins"] = sources(found.origins, found.inputs, inputs)
    if result:
        result = business.with_question(result, business.missing(choice.form, answers, inputs, result))
        result = {**result, "final": result["final"] and not state["sales_missing"], "questions": [_with_fields(choice.form, x) for x in result["questions"]], "doubts": [_with_fields(choice.form, x) for x in result["doubts"]]}
        state["result"] = result
        state["lines"] = {g: lines(result[f"{g}_regime"]) for g in ("new", "old") if f"{g}_regime" in result}
        state["workings"] = {g: explain(choice.form, inputs, result[f"{g}_regime"]) for g in state["lines"]}
    return state


def _compute(form: str, from_documents: dict, answers: dict, case: TaxCase) -> tuple[dict, dict | None, list[str]]:
    inputs = build(form, from_documents, answers, case.edits)
    inputs |= {"confirmed": list(case.confirmed), "income_year": case.income_year}
    try:
        return inputs, compute(form, inputs), []
    except ValidationError as e:
        return inputs, None, [_friendly(x) for x in e.errors()]


def _friendly(error: dict) -> str:
    place = " ".join(str(p + 1) if isinstance(p, int) else str(p).replace("_", " ") for p in error["loc"])
    text = error["msg"].removeprefix("Value error, ")
    return f"{place}: {text}" if place else text


def _needs_longer_form(form: str, result: dict) -> list[str]:
    longer = {"ITR-1": ": use ITR-2", "ITR-4": ": use ITR-3"}.get(form)
    if not longer:
        return []
    issues = [*result["issues"], *(i for g in ("new_regime", "old_regime") for i in (result.get(g) or {}).get("issues", []))]
    return list(dict.fromkeys(i.split(longer)[0] for i in issues if longer in i))


def _question(x: q.Question, found: Merged, answers: dict) -> dict:
    hints = list(found.signals.get(x.id, []))
    if x.id == "sold":
        hints += found.signals.get("sold_property", [])
    return {"id": x.id, "ask": x.ask, "help": x.help.format(year=year_in_words()), "kind": x.kind, "choices": x.choices, "hints": hints, "answer": answers.get(x.id), "answered": x.id in answers}


def _with_fields(form: str, ask: dict) -> dict:
    """The engine's question with what each field accepts, so the screen can offer the right input."""
    fields = []
    for path in ask["fields"]:
        field = field_of(form, path) or {}
        kind = {"integer": "amount", "number": "number", "boolean": "yesno", "array": "list"}.get(field.get("type"), "text")
        kind = "choice" if field.get("enum") else "date" if field.get("format") == "date" else "group" if field.get("properties") else kind
        fields.append({"path": path, "kind": kind, "choices": field.get("enum"), "help": cite(field.get("description", "")), "can_be_none": ask["id"] != "business_income" and can_be_none(form, path)})
    return {**ask, "inputs": fields}


def record(s: Session, case: TaxCase, state: dict) -> Run | None:
    """Saves the form and the result, unless nothing changed since the last time."""
    if not state["form"] or not state["result"]:
        return None
    last_form, last = case.form_checks[-1] if case.form_checks else None, case.runs[-1] if case.runs else None
    form, reasons, engine = state["form"]["form"], state["form"]["reasons"], version()
    if not last_form or (last_form.form, last_form.reasons) != (form, reasons):
        case.form_checks.append(FormCheck(form=form, reasons=reasons, rules_version=engine))
    inputs = json.loads(json.dumps(state["inputs"], default=str))
    if not last or (last.inputs, last.engine_version, last.form) != (inputs, engine, form):
        last = Run(engine_version=engine, form=form, inputs=copy.deepcopy(inputs), result=json.loads(json.dumps(state["result"], default=str)))
        case.runs.append(last)
        s.commit()
        write("tax_computed", case_id=case.id, form=form, full={"inputs": last.inputs, "result": last.result}, final=state["result"]["final"], questions_left=len(state["result"]["questions"]) + len(state["result"]["doubts"]))
    s.commit()
    return last
