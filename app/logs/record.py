"""Writes one log entry. For the entry itself, only the fields in DETAIL are accepted, and each has a fixed shape, so no figure, name or document text can get in.
An error is kept as its type and place in the code. Its message is left out, because messages can quote the client's data.
While LOG_DETAILS=on (development), `full` and the whole error are kept too, in the separate table `log_details`."""
import json
import logging
import re
import traceback
from pathlib import Path

from ..config import ROOT, setting
from ..db import Log, LogDetail, SessionMaker
from ..engine import version
from ..readers import NAMES

ACTIONS = {
    "new_case": "Case started", "rename_case": "Case renamed", "delete_case": "Case deleted", "upload": "File added", "remove_document": "File removed", "settle_values": "Figures accepted or changed",
    "answer": "Question answered", "edit": "Figures typed in", "confirm": "Facts confirmed", "put_winman": "Winman figures entered", "send_feedback": "Feedback sent",
    "change_feedback": "Feedback updated", "rerun": "All cases run again", "file_read": "File read", "tax_computed": "Tax computed", "request": "Page request",
    "computation_sheet": "Computation sheet made", "return_file": "Return file worked out", "reader": "Second reader", "app_started": "App started",
}
FORMS = ("ITR-1", "ITR-2", "ITR-3", "ITR-4")
REASONS = ("locked", "wrong_password", "other_year", "other_person", "no_figures", "bad_scan", "not_supported", "crashed")


def _count(v) -> bool:
    return isinstance(v, int) and not isinstance(v, bool) and 0 <= v < 100_000


DETAIL = {  # name -> what it may hold
    "kind": lambda v: v in NAMES, "form": lambda v: v in FORMS, "reason": lambda v: v in REASONS, "final": lambda v: isinstance(v, bool), "scanned": lambda v: isinstance(v, bool),
    "pages": _count, "figures": _count, "to_check": _count, "questions_left": _count,
    "error": lambda v: isinstance(v, str) and re.fullmatch(r"[A-Za-z_]\w{0,60}", v) is not None,
    "place": lambda v: isinstance(v, list) and all(re.fullmatch(r"[\w./-]{1,90}:\d{1,6} [\w<>]{1,60}", x) for x in v),
}


def details_on() -> bool:
    return setting("LOG_DETAILS").lower() == "on"


def write(action: str, level: str = "info", *, case_id: int | None = None, document_id: int | None = None, seconds: float | None = None, status: int | None = None,
          error: BaseException | None = None, full: dict | None = None, **detail) -> None:
    """A failure to write a log never stops the app."""
    try:
        if error is not None:
            detail |= {"error": type(error).__name__, "place": place(error)}
        kept = {k: v for k, v in detail.items() if k in DETAIL and DETAIL[k](v)}
        with SessionMaker() as s:
            log = Log(action=action if action in ACTIONS else "request", level=level if level in ("info", "warning", "error") else "error", case_id=case_id,
                      document_id=document_id, seconds=None if seconds is None else round(seconds, 2), status=status, detail=kept, engine_version=version())
            s.add(log)
            s.commit()
            full = {k: v for k, v in (full or {}).items() if v not in (None, "", {}, [])}
            if error is not None:
                full["error"] = "".join(traceback.format_exception(error))
            if full.keys() - {"request"} and details_on():  # an address alone tells nothing new
                s.add(LogDetail(log_id=log.id, case_id=case_id, data=json.loads(json.dumps(full, default=str))))
                s.commit()
    except Exception as e:
        logging.getLogger("app").error("a log entry was not saved: %s", type(e).__name__)


def place(error: BaseException) -> list[str]:
    """The last steps in our own code, then the library line that failed: file:line function."""
    frames = traceback.extract_tb(error.__traceback__)
    ours = [f for f in frames if Path(f.filename).is_relative_to(ROOT) and ".venv" not in f.filename]
    out = [f"{Path(f.filename).relative_to(ROOT)}:{f.lineno} {f.name}" for f in ours[-5:]]
    if frames and frames[-1] not in ours:
        path = Path(frames[-1].filename)
        out.append(f"{path.parent.name}/{path.name}:{frames[-1].lineno} {frames[-1].name}")
    return out
