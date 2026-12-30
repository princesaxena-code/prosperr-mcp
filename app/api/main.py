"""Run on this computer: .venv/bin/python -m app"""
import threading
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any, Literal

from fastapi import Depends, FastAPI, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from sqlalchemy import delete, select
from sqlalchemy.orm import Session
from starlette.formparsers import MultiPartParser

from ..config import MAX_FILE_BYTES, ROOT
from ..db import Answer, Document, Event, LogDetail, TaxCase, session
from ..engine import FIRST, MODELS, YEARS, in_words_of_the_act, in_year, version
from ..engine import schema as schema_of
from ..intake.checklist import AddedFile, checklist
from ..intake.build import known, none_value
from ..intake.corrections import NO_EFFECT, ROWS_DIFFER, newest_first, with_gross
from ..intake.questions import BY_ID
from ..reading import docling_reader, pipeline
from ..readers import NAMES
from ..reading.rows import day
from ..logs import online
from ..logs.record import write
from . import logs, output
from .feedback import PERSONAL, _case, comparisons, router
from .work import merged, record, work

MultiPartParser.spool_max_size = MAX_FILE_BYTES + 1  # an upload stays in memory; by default a larger one goes to a temporary file
HOSTS = ("localhost", "127.0.0.1", "testserver")


@asynccontextmanager
async def lifespan(_: FastAPI):
    threading.Thread(target=_warm_up, daemon=True).start()
    write("app_started")
    stop = threading.Event()
    threading.Thread(target=online.keep_sending, args=(stop,), daemon=True).start()
    yield
    stop.set()


def _warm_up() -> None:
    try:
        docling_reader.warm_up()
    except Exception:  # it is loaded again with the first file, where a failure is shown
        pass


app = FastAPI(title="Prosperr", lifespan=lifespan, docs_url=None, redoc_url=None, openapi_url=None)
app.include_router(router)
app.include_router(logs.router)
app.include_router(output.router)
app.middleware("http")(logs.log_requests)


@app.middleware("http")
async def only_this_computer(request: Request, call_next):
    """There is no login yet, so other computers and other websites are turned away."""
    if request.url.hostname not in HOSTS:
        return JSONResponse({"detail": "Open this app on the computer it runs on"}, 403)
    origin = request.headers.get("origin")
    if origin and origin.split("://")[-1].split(":")[0] not in HOSTS:
        return JSONResponse({"detail": "Not allowed from another website"}, 403)
    return await call_next(request)


class Label(BaseModel):
    label: str = Field(min_length=1, max_length=60)


class NewCase(Label):
    income_year: Literal[YEARS]  # there is no default: the user has to choose


class ValueChange(BaseModel):
    ids: list[int]
    confirmed: bool = True
    corrected: str | None = None  # for one value only


class AnswerIn(BaseModel):
    value: Any


class Edit(BaseModel):
    path: str
    value: Any = None
    none: bool = False  # the user said there is none


class Settle(BaseModel):
    ids: list[str]


@app.get("/api/cases")
def cases(s: Session = Depends(session)) -> list[dict]:
    out = []
    for c in s.scalars(select(TaxCase).order_by(TaxCase.id.desc())):
        run = c.runs[-1] if c.runs else None
        out.append({"id": c.id, "label": c.label, "income_year": c.income_year, "documents": len(c.documents), "form": c.form_checks[-1].form if c.form_checks else (work(c)["form"] or {}).get("form"), "typed": bool(c.edits),
                    "final": bool(run and run.result.get("final")), "winman": len(c.winman), "feedback": len(c.feedback), "created_at": c.created_at.isoformat()})
    return out


@app.post("/api/cases")
def new_case(body: NewCase, request: Request, s: Session = Depends(session)) -> dict:
    case = TaxCase(label=_label(body), income_year=body.income_year, edits=[], confirmed=[])
    s.add(case)
    s.commit()
    request.state.case_id = case.id
    return state(case.id, s)


@app.patch("/api/cases/{case_id}")
def rename_case(case_id: int, body: Label, s: Session = Depends(session)) -> dict:
    _case(s, case_id).label = _label(body)
    s.commit()
    return state(case_id, s)


def _label(body: Label) -> str:
    if PERSONAL.search(body.label):
        raise HTTPException(422, "Use a label such as Case 12, not a PAN or Aadhaar number")
    if not body.label.strip():
        raise HTTPException(422, "Enter a name for the case")
    return body.label.strip()


@app.delete("/api/cases/{case_id}")
def delete_case(case_id: int, s: Session = Depends(session)) -> dict:
    s.delete(_case(s, case_id))
    s.execute(delete(LogDetail).where(LogDetail.case_id == case_id))
    s.commit()
    return {"deleted": case_id}


@app.get("/api/cases/{case_id}")
def state(case_id: int, s: Session = Depends(session)) -> dict:
    case = _case(s, case_id)
    current = work(case)
    files = [_document(d) for d in case.documents]
    with in_year(case.income_year):
        todo = in_words_of_the_act(checklist([_file(d) for d in case.documents], current))
        current["notes"] = in_words_of_the_act(current["notes"])
    return {"id": case.id, "label": case.label, "income_year": case.income_year, "engine_version": version(), "documents": files, **current, "checklist": todo,
            "comparison": comparisons(case, current), "winman": {w.regime: {"lines": w.lines, "winman_version": w.winman_version} for w in case.winman},
            "feedback": len(case.feedback)}


def _file(d: Document) -> AddedFile:
    return AddedFile(d.kind, NAMES.get(d.kind, d.kind), d.source, d.status, d.problem, frozenset(v.field for v in d.values))


def _document(d: Document) -> dict:
    return {"id": d.id, "kind": d.kind, "name": NAMES.get(d.kind, d.kind), "source": d.source, "status": d.status, "problem": d.problem, "pages": d.pages,
            "values": [{k: getattr(v, k) for k in ("id", "field", "label", "group", "kind", "value", "page", "text", "status", "readings", "note", "confirmed", "corrected")}
                       for v in d.values]}


@app.post("/api/cases/{case_id}/documents")
async def upload(case_id: int, request: Request, file: UploadFile = File(), password: str = Form(""), replaces: int | None = Form(None), s: Session = Depends(session)) -> dict:
    case = _case(s, case_id)
    data = await file.read(MAX_FILE_BYTES + 1)
    request.state.full = {"file": file.filename, "bytes": len(data)}
    if len(data) > MAX_FILE_BYTES:
        raise HTTPException(413, "The file is larger than 25 MB")
    if not data:
        raise HTTPException(422, "The file is empty")
    mark = pipeline.fingerprint(data)
    for d in list(case.documents):  # a locked, failed or unread file can be sent again
        if d.id == replaces or d.fingerprint == mark and (d.status in ("needs_password", "failed") or d.status == "done" and d.problem):
            case.documents.remove(d)
        elif d.fingerprint == mark:
            raise HTTPException(409, "This file is already in the case")
    document = Document(fingerprint=mark)
    case.documents.append(document)
    s.commit()
    request.state.document_id = document.id
    pipeline.submit(document.id, data, password, file.filename or "")
    return {"id": document.id}


@app.delete("/api/documents/{document_id}")
def remove_document(document_id: int, request: Request, s: Session = Depends(session)) -> dict:
    d = s.get(Document, document_id)
    if not d:
        raise HTTPException(404, "No such document")
    case = s.get(TaxCase, d.case_id)
    request.state.case_id = case.id
    case.documents.remove(d)
    if not any(x.status == "done" for x in case.documents):
        case.pan_mark = None
    s.commit()
    return {"deleted": document_id}


@app.get("/api/cases/{case_id}/timeline")
def timeline(case_id: int, after: int = 0, s: Session = Depends(session)) -> dict:
    """New steps since `after`, for the live timeline."""
    found = s.scalars(select(Event).join(Document).where(Document.case_id == case_id, Event.id > after).order_by(Event.id)).all()
    documents = s.scalars(select(Document).where(Document.case_id == case_id).order_by(Document.id)).all()
    return {"events": [{"id": e.id, "document_id": e.document_id, "step": e.step, "state": e.state, "text": e.text, "detail": e.detail, "at": e.at.isoformat()} for e in found],
            "documents": [{"id": d.id, "kind": d.kind, "name": NAMES.get(d.kind, d.kind), "status": d.status, "problem": d.problem} for d in documents]}


@app.get("/api/documents/{document_id}/text")
def text(document_id: int, s: Session = Depends(session)) -> list[dict]:
    d = s.get(Document, document_id)
    if not d:
        raise HTTPException(404, "No such document")
    return [{"page": t.page, "text": t.text} for t in d.texts]


@app.post("/api/cases/{case_id}/values")
def settle_values(case_id: int, body: ValueChange, s: Session = Depends(session)) -> dict:
    case = _case(s, case_id)
    values = {v.id: v for d in case.documents for v in d.values}
    if not set(body.ids) <= set(values):
        raise HTTPException(404, "No such figure in this case")
    if body.corrected is not None:
        if len(body.ids) != 1:
            raise HTTPException(422, "Correct one figure at a time")
        v = values[body.ids[0]]
        corrected = body.corrected.replace(",", "").strip()
        if v.kind == "amount" and not corrected.removeprefix("-").isdigit() or v.kind == "date" and not day(corrected):
            raise HTTPException(422, "Enter whole rupees" if v.kind == "amount" else "Enter a date")
        old, before = v.corrected if v.corrected is not None else v.value, _facts(case)
        v.corrected = corrected if corrected != v.value else None
        if v.kind == "amount":
            with_gross(next(d.values for d in case.documents if v in d.values), v, int(old))
    for i in body.ids:
        values[i].confirmed = body.confirmed
    told = _latest_counts(case, before) if body.corrected is not None and corrected != old else ""
    s.commit()
    return {**state(case_id, s), "told": {"id": body.ids[0], "text": told} if told else None}


def _facts(case: TaxCase) -> tuple[dict, dict | None]:
    return merged(case).inputs, work(case).get("inputs")


def _latest_counts(case: TaxCase, before: tuple[dict, dict | None]) -> str:
    """Puts a correction over an older typed value. What to tell the user if the tax does not follow."""
    case.edits, sure = newest_first(case.edits, before[0], merged(case).inputs)
    now = work(case).get("inputs")
    return ROWS_DIFFER if not sure else NO_EFFECT if before[1] is not None and now == before[1] else ""


@app.put("/api/cases/{case_id}/answers/{question}")
def answer(case_id: int, question: str, body: AnswerIn, s: Session = Depends(session)) -> dict:
    case, q = _case(s, case_id), BY_ID.get(question)
    if not q:
        raise HTTPException(404, "No such question")
    v = body.value
    fine = {"yesno": isinstance(v, bool), "amount": isinstance(v, int) and not isinstance(v, bool) and v >= 0, "date": isinstance(v, str) and day(v) is not None,
            "choice": v in [c for c, _ in q.choices]}[q.kind]
    if v is not None and not fine:
        raise HTTPException(422, "That does not answer the question")
    for a in [a for a in case.answers if a.question == question]:
        case.answers.remove(a)
    if v is not None:  # None takes the answer back
        case.answers.append(Answer(question=question, value={"value": v}))
    s.commit()
    return state(case_id, s)


@app.post("/api/cases/{case_id}/edits")
def edit(case_id: int, body: list[Edit], s: Session = Depends(session)) -> dict:
    """Figures typed by the user. A newer value for a field replaces the older one, and a whole list replaces changes inside it."""
    case = _case(s, case_id)
    form = (work(case)["form"] or {}).get("form", "ITR-1")
    form = form if form in MODELS else "ITR-2"
    edits = list(case.edits)
    for e in body:
        if e.path in ("confirmed", "income_year") or not known(form, e.path):
            raise HTTPException(422, f"Unknown field {e.path}")
        try:
            value = none_value(form, e.path) if e.none else e.value
        except ValueError as problem:
            raise HTTPException(422, str(problem)) from problem
        edits = [x for x in edits if x[0] != e.path and not x[0].startswith((f"{e.path}.", f"{e.path}["))] + [[e.path, value]]
    case.edits = edits
    s.commit()
    return state(case_id, s)


@app.post("/api/cases/{case_id}/confirm")
def confirm(case_id: int, body: Settle, s: Session = Depends(session)) -> dict:
    """The user says that a doubtful figure is right, or approves the list of facts."""
    case = _case(s, case_id)
    if any(i.startswith("approve") for i in body.ids) and work(case)["to_confirm"]:
        raise HTTPException(409, "Check the figures read from the documents first")
    case.confirmed = list(dict.fromkeys([*case.confirmed, *body.ids]))
    s.commit()
    current = work(case)
    if current["result"] and current["result"]["final"]:
        record(s, case, current)
    return state(case_id, s)


@app.get("/api/schema/{form}")
def schema(form: str, income_year: Literal[YEARS] = FIRST) -> dict:
    if form not in MODELS:
        raise HTTPException(404, "No such form")
    with in_year(income_year):
        return schema_of(form)


SCREENS = ROOT / "ui" / "dist"
if (SCREENS / "index.html").exists():
    app.mount("/assets", StaticFiles(directory=SCREENS / "assets"), name="assets")

    @app.get("/{path:path}", include_in_schema=False)
    def screens(path: str) -> FileResponse:
        if path.startswith("api/"):
            raise HTTPException(404, "Not found")
        file: Path = (SCREENS / path).resolve()
        return FileResponse(file if path and file.is_file() and file.is_relative_to(SCREENS.resolve()) else SCREENS / "index.html")
