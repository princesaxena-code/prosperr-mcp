"""Winman's figures, the comparison, one-click feedback, and running every saved case again on the current engine."""
import csv
import io
import re

from fastapi import APIRouter, Depends, HTTPException, Response
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..db import Feedback, TaxCase, WinmanResult, session
from ..engine import version
from ..results.compare import compare
from ..results.lines import LINES
from .work import record, work

router = APIRouter(prefix="/api")
STATUSES = ("new", "checking", "fixed", "no_change", "later")
CAUSES = ("", "our_bug", "our_entry", "winman_entry", "winman_differs_from_act", "not_supported", "rounding")
PERSONAL = re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b|\b(?:\d{4}[ -]?){2}\d{4}\b", re.I)


class WinmanIn(BaseModel):
    lines: dict[str, int]
    winman_version: str = Field("", max_length=40)


class FeedbackIn(BaseModel):
    regime: str
    note: str = Field("", max_length=2000)


class FeedbackChange(BaseModel):
    status: str | None = None
    cause: str | None = None
    fixed_in: str | None = Field(None, max_length=60)


def _case(s: Session, case_id: int) -> TaxCase:
    case = s.get(TaxCase, case_id)
    if not case:
        raise HTTPException(404, "No such case")
    return case


def comparisons(case: TaxCase, state: dict) -> dict:
    ours = state.get("lines") or {}
    return {w.regime: {**compare(ours[w.regime], w.lines), "winman_version": w.winman_version} for w in case.winman if w.regime in ours}


@router.get("/lines")
def line_names() -> list[dict]:
    return [{"line": name, "label": label, "part": part} for name, label, part in LINES]


@router.put("/cases/{case_id}/winman/{regime}")
def put_winman(case_id: int, regime: str, body: WinmanIn, s: Session = Depends(session)) -> dict:
    case = _case(s, case_id)
    if regime not in ("new", "old"):
        raise HTTPException(422, "The regime is new or old")
    state = work(case)
    if regime not in (state.get("lines") or {}):
        raise HTTPException(409, "Compute this case first")
    try:
        compare(state["lines"][regime], body.lines)
    except ValueError as e:
        raise HTTPException(422, str(e)) from e
    for w in [w for w in case.winman if w.regime == regime]:
        case.winman.remove(w)
    case.winman.append(WinmanResult(regime=regime, lines=body.lines, winman_version=body.winman_version))
    s.commit()
    record(s, case, state)
    return comparisons(case, state)


@router.post("/cases/{case_id}/feedback")
def send_feedback(case_id: int, body: FeedbackIn, s: Session = Depends(session)) -> dict:
    case = _case(s, case_id)
    if PERSONAL.search(body.note):
        raise HTTPException(422, "The note seems to contain a PAN or Aadhaar number. Remove it and send again")
    state = work(case)
    compared = comparisons(case, state).get(body.regime)
    if not compared:
        raise HTTPException(409, "Enter Winman's figures for this regime first")
    run = record(s, case, state)
    given = next(w for w in case.winman if w.regime == body.regime)
    item = Feedback(run_id=run.id, case_label=case.label, form=run.form, regime=body.regime, engine_version=run.engine_version, winman_version=given.winman_version,
                    inputs=run.inputs, ours=state["lines"][body.regime], winman=dict(given.lines), note=body.note,
                    differences=[r for r in compared["rows"] if r["state"] in ("different", "rounding")])
    case.feedback.append(item)
    s.commit()
    return _shown(item)


def _shown(f: Feedback) -> dict:
    return {k: getattr(f, k) for k in ("id", "case_id", "case_label", "form", "regime", "engine_version", "winman_version", "inputs", "ours", "winman", "differences",
                                       "note", "status", "cause", "fixed_in")} | {"at": f.at.isoformat()}


@router.get("/feedback")
def list_feedback(s: Session = Depends(session)) -> list[dict]:
    return [_shown(f) for f in s.scalars(select(Feedback).order_by(Feedback.id.desc()))]


@router.patch("/feedback/{feedback_id}")
def change_feedback(feedback_id: int, body: FeedbackChange, s: Session = Depends(session)) -> dict:
    item = s.get(Feedback, feedback_id)
    if not item:
        raise HTTPException(404, "No such feedback")
    if body.status is not None and body.status not in STATUSES or body.cause is not None and body.cause not in CAUSES:
        raise HTTPException(422, "Unknown status or cause")
    for name, value in body.model_dump(exclude_none=True).items():
        setattr(item, name, value)
    s.commit()
    return _shown(item)


@router.get("/feedback.csv")
def feedback_csv(s: Session = Depends(session)) -> Response:
    out = io.StringIO()
    sheet = csv.writer(out)
    sheet.writerow(["Feedback", "Case", "Form", "Regime", "Line", "Prosperr", "Winman", "Difference", "Status", "Cause", "Note", "Engine", "Winman version", "Date"])
    for f in s.scalars(select(Feedback).order_by(Feedback.id)):
        for d in f.differences:
            row = [f.id, f.case_label, f.form, f.regime, d["label"], d["ours"], d["winman"], d["difference"], f.status, f.cause, f.note, f.engine_version, f.winman_version,
                   f"{f.at:%Y-%m-%d}"]
            sheet.writerow([f"'{c}" if isinstance(c, str) and c[:1] in "=+-@" else c for c in row])  # so a spreadsheet does not run it
    return Response(out.getvalue(), media_type="text/csv", headers={"Content-Disposition": "attachment; filename=prosperr-feedback.csv"})


@router.post("/rerun")
def rerun(s: Session = Depends(session)) -> dict:
    """Every case with Winman figures, on the engine as it is now, against how it stood at its last run."""
    out = []
    for case in s.scalars(select(TaxCase).order_by(TaxCase.id)):
        if not case.winman:
            continue
        before = case.runs[-1] if case.runs else None
        was = {}
        if before:
            from ..results.lines import lines
            was = {g: lines(before.result[f"{g}_regime"]) for g in ("new", "old") if f"{g}_regime" in before.result}
        state = work(case)
        now = comparisons(case, state)
        for w in case.winman:
            old = compare(was[w.regime], w.lines)["state"] if w.regime in was else None
            new = now[w.regime]["state"] if w.regime in now else "not_computed"
            good = ("matched", "partly_matched")
            change = "newly_different" if old in good and new not in good else "fixed" if old not in (None, *good) and new in good else "same"
            out.append({"case_id": case.id, "case": case.label, "form": state["form"]["form"] if state["form"] else None, "regime": w.regime, "before": old, "now": new,
                        "change": change, "first_difference": now.get(w.regime, {}).get("first_difference")})
        record(s, case, state)
    return {"engine_version": version(), "cases": out}
