"""The Logs page, and the middleware that logs each action and each failed request."""
import json
import logging
import time

from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import JSONResponse, Response
from sqlalchemy import select
from sqlalchemy.orm import Session
from starlette.concurrency import run_in_threadpool

from ..db import Log, LogDetail, session
from ..logs import online
from ..logs.record import ACTIONS, details_on, write

router = APIRouter(prefix="/api")
PAGE = 100


@router.get("/logs")
def logs(level: str = "", case_id: int | None = None, before: int | None = None, s: Session = Depends(session)) -> dict:
    query = select(Log).order_by(Log.id.desc()).limit(PAGE)
    if level == "problems":
        query = query.where(Log.level != "info")
    if case_id is not None:
        query = query.where(Log.case_id == case_id)
    if before:
        query = query.where(Log.id < before)
    found = s.scalars(query).all()
    detailed = set(s.scalars(select(LogDetail.log_id).where(LogDetail.log_id.in_([x.id for x in found]))))
    return {"logs": [{k: getattr(x, k) for k in ("id", "level", "case_id", "document_id", "seconds", "status", "detail", "engine_version")}
                     | {"action": ACTIONS[x.action], "full": x.id in detailed, "at": f"{x.at:%Y-%m-%dT%H:%M:%S}Z"} for x in found],
            "more": len(found) == PAGE, "online": online.status(), "details_on": details_on()}


@router.get("/logs/{log_id}")
def full_details(log_id: int, s: Session = Depends(session)) -> dict:
    found = s.get(LogDetail, log_id)
    if not found:
        raise HTTPException(404, "No details were kept for this entry")
    return found.data


async def log_requests(request: Request, call_next):
    started, error, full = time.monotonic(), None, {}
    if request.url.path.startswith("/api/") and details_on():
        full["request"] = f"{request.method} {request.url.path}"
        if request.headers.get("content-type", "").startswith("application/json"):  # not an upload: it may carry a password
            full["sent"] = _json(await request.body())
    try:
        response = await call_next(request)
    except Exception as e:
        logging.getLogger("app").exception("request failed")
        error, response = e, JSONResponse({"detail": "Something went wrong. The details are on the Logs page"}, 500)
    if request.url.path.startswith("/api/") and (request.method != "GET" or response.status_code >= 400):
        endpoint, ids = request.scope.get("endpoint"), request.scope.get("path_params") or {}
        numbers = {k: int(v) for k in ("case_id", "document_id") if str(v := ids.get(k, getattr(request.state, k, ""))).isdigit()}
        code = response.status_code
        if code >= 400 and full and error is None:
            body = b"".join([part async for part in response.body_iterator])
            full["answer"] = _json(body)
            response = Response(body, code, dict(response.headers))
        full |= getattr(request.state, "full", {}) if full else {}
        await run_in_threadpool(write, getattr(endpoint, "__name__", "request"), "error" if code >= 500 else "warning" if code >= 400 else "info",
                                seconds=time.monotonic() - started, status=code, error=error, full=full, **numbers)
    return response


def _json(body: bytes):
    try:
        return json.loads(body)
    except ValueError:
        return body.decode(errors="replace")
