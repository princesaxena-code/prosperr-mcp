"""Copies the logs to a PostgreSQL database online, if its link is in data/settings.env. With LOG_DETAILS_ONLINE=on the real data
behind them is copied too, and deleted there once its case is deleted here. Nothing else is ever sent.
Entries wait on this computer until they are sent. Each has its own id, so one sent twice is still kept once."""
import logging
import threading
from datetime import datetime, timezone

from sqlalchemy import JSON, Column, DateTime, Engine, Float, Integer, MetaData, String, Table, create_engine, delete, func, select, text, update
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.engine import make_url
from sqlalchemy.exc import ArgumentError, DataError, SQLAlchemyError
from sqlalchemy.pool import NullPool

from ..config import computer, setting
from ..db import Log, LogDetail, SessionMaker

BATCH, EVERY, SLOWEST = 200, 20, 300  # entries at a time; seconds between tries, and at most after failures
SENT = ("uid", "at", "level", "action", "case_id", "document_id", "seconds", "status", "detail", "engine_version")
# Its own schema: some providers publish the default one over the web.
_schema = MetaData(schema="prosperr")
ONLINE = Table("logs", _schema, Column("uid", String(32), primary_key=True), Column("computer", String(16), nullable=False, index=True),
               Column("at", DateTime(timezone=True), nullable=False, index=True), Column("level", String(10), nullable=False), Column("action", String(40), nullable=False),
               Column("case_id", Integer), Column("document_id", Integer), Column("seconds", Float), Column("status", Integer), Column("detail", JSON), Column("engine_version", String(40)))
DETAILS = Table("log_details", _schema, Column("uid", String(32), primary_key=True), Column("computer", String(16), nullable=False), Column("at", DateTime(timezone=True), nullable=False),
                Column("case_id", Integer, index=True), Column("data", JSON, nullable=False))
_state = {"last_sent": None, "problem": ""}


class BadLink(Exception):
    pass


def connect(link: str) -> Engine:
    try:
        url = make_url(link)
    except ArgumentError:
        raise BadLink from None  # the original error would show the link, with its password
    if url.get_backend_name() not in ("postgresql", "postgres") or not url.host:
        raise BadLink
    url = url.set(drivername="postgresql+psycopg")
    if url.host not in ("localhost", "127.0.0.1") and url.query.get("sslmode") not in ("verify-ca", "verify-full"):
        url = url.update_query_dict({"sslmode": "require"})  # never send without encryption
    return create_engine(url, poolclass=NullPool, hide_parameters=True, connect_args={"connect_timeout": 10, "prepare_threshold": None})


def details_online() -> bool:
    return setting("LOG_DETAILS_ONLINE").lower() == "on"


def _send_details(engine: Engine) -> None:
    """One at a time, as each can hold a whole document."""
    while True:
        with SessionMaker() as s:
            found = s.execute(select(LogDetail, Log).join(Log, Log.id == LogDetail.log_id).where(LogDetail.sent.is_(False)).order_by(Log.id).limit(1)).first()
            if not found:
                return
            detail, log = found
            row = {"uid": log.uid, "computer": computer(), "at": log.at.replace(tzinfo=timezone.utc), "case_id": detail.case_id, "data": detail.data}
            try:
                _insert_detail(engine, row)
            except DataError:  # one entry the server cannot store must not hold up the rest
                _insert_detail(engine, row | {"data": {"problem": "These details could not be stored online. They are on the computer that logged them"}})
            s.execute(update(LogDetail).where(LogDetail.log_id == log.id).values(sent=True))
            s.commit()


def _insert_detail(engine: Engine, row: dict) -> None:
    with engine.begin() as online:
        online.execute(insert(DETAILS).on_conflict_do_nothing(index_elements=["uid"]), row)


def send(link: str) -> int:
    """Sends everything that waits, and returns how many log entries. Details go first: then a deletion that follows always finds them."""
    engine, total = connect(link), 0
    with engine.begin() as online:
        if not online.scalar(text("select to_regclass('prosperr.log_details')")):
            online.execute(text("create schema if not exists prosperr"))
            _schema.create_all(online)
    if details_online():
        _send_details(engine)
    while True:
        with SessionMaker() as s:
            waiting = s.scalars(select(Log).where(Log.sent.is_(False)).order_by(Log.id).limit(BATCH)).all()
            if not waiting:
                return total
            rows = [{**{k: getattr(x, k) for k in SENT}, "at": x.at.replace(tzinfo=timezone.utc), "computer": computer()} for x in waiting]
            with engine.begin() as online:
                online.execute(insert(ONLINE).on_conflict_do_nothing(index_elements=["uid"]), rows)
                for r in rows:
                    if r["action"] == "delete_case" and r["status"] == 200:  # only what came before: a new case can get the same number
                        online.execute(delete(DETAILS).where(DETAILS.c.computer == r["computer"], DETAILS.c.case_id == r["case_id"], DETAILS.c.at <= r["at"]))
            s.execute(update(Log).where(Log.id.in_([x.id for x in waiting])).values(sent=True))  # only after the copy is safe
            s.commit()
            total += len(waiting)


def attempt() -> bool:
    """One try. The outcome is kept for the Logs page, in words that never show the link."""
    link = setting("LOGS_DATABASE_URL")
    if not link:
        _state["problem"] = ""
        return True
    try:
        send(link)
        _state.update(last_sent=datetime.now(timezone.utc), problem="")
        return True
    except BadLink:
        _state["problem"] = "The link in data/settings.env is not a PostgreSQL link"
    except SQLAlchemyError as e:
        words = str(getattr(e, "orig", "")).lower()
        _state["problem"] = ("The user name or password was refused" if "authentication" in words or "password" in words
                             else "That user is not allowed to create or write the table" if "permission denied" in words else "The online database could not be reached")
        logging.getLogger("app").warning("logs were not sent: %s", type(e).__name__)
    except Exception as e:
        _state["problem"] = "The logs could not be sent"
        logging.getLogger("app").warning("logs were not sent: %s", type(e).__name__)
    return False


def status() -> dict:
    with SessionMaker() as s:
        waiting = s.scalar(select(func.count()).select_from(Log).where(Log.sent.is_(False)))
        if details_online():
            waiting += s.scalar(select(func.count()).select_from(LogDetail).where(LogDetail.sent.is_(False)))
    last = _state["last_sent"]
    return {"connected": bool(setting("LOGS_DATABASE_URL")), "details": details_online(), "waiting": waiting, "last_sent": last.isoformat() if last else None, "problem": _state["problem"]}


def keep_sending(stop: threading.Event) -> None:
    pause = EVERY
    while not stop.is_set():
        pause = EVERY if attempt() else min(pause * 2, SLOWEST)
        stop.wait(pause)
