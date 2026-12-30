"""The computation sheet and the return file. Names, PAN and bank details come as form fields: they are used in memory for this one answer, and never stored or logged."""
import json
import re
from typing import Literal

from fastapi import APIRouter, Depends, File, Form, HTTPException, Response, UploadFile
from sqlalchemy.orm import Session

from prosperr.common import year_in_words

from ..config import MAX_FILE_BYTES
from ..db import session
from ..engine import in_year
from ..filing.make import make
from ..output.sheet import sheet
from .feedback import _case
from .work import work

router = APIRouter(prefix="/api")
Regime = Literal["new", "old"]


@router.post("/cases/{case_id}/sheet")
def computation_sheet(case_id: int, regime: Regime = Form(), name: str = Form("", max_length=125), pan: str = Form("", max_length=10), s: Session = Depends(session)) -> Response:
    case, state = _computed(s, case_id, regime)
    pan = pan.strip().upper()
    if pan and not re.fullmatch(r"[A-Z]{5}\d{4}[A-Z]", pan):
        raise HTTPException(422, "A PAN has 5 letters, 4 digits and a letter")
    with in_year(case.income_year):
        year = year_in_words()
    return Response(_quietly(sheet, state, regime, year, name.strip(), pan), media_type="application/pdf")


@router.post("/cases/{case_id}/return-file")
def return_file(case_id: int, regime: Regime = Form(), typed: str = Form("{}"), prefilled: UploadFile | None = File(None), s: Session = Depends(session)) -> dict:
    """What is still needed for the file, and the file itself once nothing is."""
    case, state = _computed(s, case_id, regime)
    details = _object(typed, "The details could not be read")
    portal = _object(prefilled.file.read(MAX_FILE_BYTES + 1), "This is not the portal's prefilled file. Download it as JSON from the e-filing portal") if prefilled else None
    if portal is not None and "personalInfo" not in portal:
        raise HTTPException(422, "This is not the portal's prefilled file. Download it as JSON from the e-filing portal")
    final = state["result"]["final"] and not state["sales_missing"]
    made = _quietly(make, state["form"]["form"], {**state["inputs"], "income_year": case.income_year}, regime, portal, {str(k): str(v) for k, v in details.items()}, final)
    return {**made._asdict(), "file": made.file if made.ready else None}


def _computed(s: Session, case_id: int, regime: str) -> tuple:
    case = _case(s, case_id)
    state = work(case)
    if not state["result"] or regime not in state.get("lines", {}):
        raise HTTPException(409, "The tax of this case is not worked out yet")
    return case, state


def _object(text: str | bytes, problem: str) -> dict:
    try:
        found = json.loads(text)
    except ValueError:
        found = None
    if not isinstance(found, dict):
        raise HTTPException(422, problem)
    return found


def _quietly(work_, *given):
    """An error's message can quote the client's details, and detailed logs keep it. Only its type and place go on.
    The new error is raised outside `except`: inside it, Python ties the old one to it, and the server would log both."""
    try:
        return work_(*given)
    except Exception as e:
        bare = RuntimeError(type(e).__name__).with_traceback(e.__traceback__)
    raise bare
