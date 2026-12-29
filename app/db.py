"""The database. SQLite on one computer; set DATABASE_URL for PostgreSQL. No names, PAN, Aadhaar or original files are kept, except in `log_details` during development."""
from collections.abc import Iterator
from datetime import datetime, timezone
from uuid import uuid4

from sqlalchemy import JSON, Engine, ForeignKey, Text, create_engine, event, inspect, text
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship, sessionmaker

from .config import DATA, DATABASE_URL


def now() -> datetime:
    return datetime.now(timezone.utc)


class Table(DeclarativeBase):
    type_annotation_map = {dict: JSON, list: JSON}


class TaxCase(Table):
    __tablename__ = "cases"
    id: Mapped[int] = mapped_column(primary_key=True)
    label: Mapped[str]
    income_year: Mapped[str] = mapped_column(default="2025-26")  # chosen when the case is made and never changed; older cases are all of this year
    created_at: Mapped[datetime] = mapped_column(default=now)
    pan_mark: Mapped[str | None]  # keyed fingerprint, only to check that files belong together
    edits: Mapped[list] = mapped_column(default=list)  # [path, value] typed by the user, on top of documents and answers
    confirmed: Mapped[list] = mapped_column(default=list)  # ids of the engine's questions the user has settled
    documents: Mapped[list["Document"]] = relationship(cascade="all, delete-orphan", order_by="Document.id")
    answers: Mapped[list["Answer"]] = relationship(cascade="all, delete-orphan")
    form_checks: Mapped[list["FormCheck"]] = relationship(cascade="all, delete-orphan", order_by="FormCheck.id")
    runs: Mapped[list["Run"]] = relationship(cascade="all, delete-orphan", order_by="Run.id")
    winman: Mapped[list["WinmanResult"]] = relationship(cascade="all, delete-orphan")
    feedback: Mapped[list["Feedback"]] = relationship(cascade="all, delete-orphan")


class Document(Table):
    __tablename__ = "documents"
    id: Mapped[int] = mapped_column(primary_key=True)
    case_id: Mapped[int] = mapped_column(ForeignKey("cases.id"))
    kind: Mapped[str] = mapped_column(default="unknown")
    source: Mapped[str] = mapped_column(default="")  # employer's TAN and the like, to tell two of a kind apart
    status: Mapped[str] = mapped_column(default="reading")  # reading, needs_password, done, failed
    problem: Mapped[str] = mapped_column(default="")
    fingerprint: Mapped[str]
    pages: Mapped[int] = mapped_column(default=0)
    reader_version: Mapped[str] = mapped_column(default="")
    added_at: Mapped[datetime] = mapped_column(default=now)
    texts: Mapped[list["DocumentText"]] = relationship(cascade="all, delete-orphan", order_by="DocumentText.page")
    values: Mapped[list["ExtractedValue"]] = relationship(cascade="all, delete-orphan", order_by="ExtractedValue.id")
    events: Mapped[list["Event"]] = relationship(cascade="all, delete-orphan", order_by="Event.id")


class DocumentText(Table):
    __tablename__ = "document_text"
    id: Mapped[int] = mapped_column(primary_key=True)
    document_id: Mapped[int] = mapped_column(ForeignKey("documents.id"))
    page: Mapped[int]
    text: Mapped[str] = mapped_column(Text)


class ExtractedValue(Table):
    __tablename__ = "extracted_values"
    id: Mapped[int] = mapped_column(primary_key=True)
    document_id: Mapped[int] = mapped_column(ForeignKey("documents.id"))
    field: Mapped[str]
    label: Mapped[str]
    group: Mapped[str] = mapped_column(default="")  # which bank, employer or deductor
    kind: Mapped[str] = mapped_column(default="amount")  # amount, date or text
    value: Mapped[str]
    page: Mapped[int] = mapped_column(default=1)
    text: Mapped[str] = mapped_column(Text, default="")  # the line it was read from
    status: Mapped[str]  # agreed, exact, check
    readings: Mapped[dict] = mapped_column(default=dict)  # what each reader saw
    note: Mapped[str] = mapped_column(default="")
    confirmed: Mapped[bool] = mapped_column(default=False)
    corrected: Mapped[str | None]


class Event(Table):
    """One step of reading a document, as shown on the timeline."""
    __tablename__ = "events"
    id: Mapped[int] = mapped_column(primary_key=True)
    document_id: Mapped[int] = mapped_column(ForeignKey("documents.id"))
    step: Mapped[str]
    state: Mapped[str]  # started, done, problem
    text: Mapped[str] = mapped_column(default="")
    detail: Mapped[dict] = mapped_column(default=dict)
    at: Mapped[datetime] = mapped_column(default=now)


class Answer(Table):
    __tablename__ = "answers"
    id: Mapped[int] = mapped_column(primary_key=True)
    case_id: Mapped[int] = mapped_column(ForeignKey("cases.id"))
    question: Mapped[str]
    value: Mapped[dict]  # {"value": ...}
    at: Mapped[datetime] = mapped_column(default=now)


class FormCheck(Table):
    __tablename__ = "form_checks"
    id: Mapped[int] = mapped_column(primary_key=True)
    case_id: Mapped[int] = mapped_column(ForeignKey("cases.id"))
    form: Mapped[str]
    reasons: Mapped[list]
    rules_version: Mapped[str]
    at: Mapped[datetime] = mapped_column(default=now)


class Run(Table):
    __tablename__ = "runs"
    id: Mapped[int] = mapped_column(primary_key=True)
    case_id: Mapped[int] = mapped_column(ForeignKey("cases.id"))
    engine_version: Mapped[str]
    form: Mapped[str]
    inputs: Mapped[dict]
    result: Mapped[dict]
    at: Mapped[datetime] = mapped_column(default=now)


class WinmanResult(Table):
    __tablename__ = "winman_results"
    id: Mapped[int] = mapped_column(primary_key=True)
    case_id: Mapped[int] = mapped_column(ForeignKey("cases.id"))
    regime: Mapped[str]
    winman_version: Mapped[str] = mapped_column(default="")
    lines: Mapped[dict]
    at: Mapped[datetime] = mapped_column(default=now)


class Feedback(Table):
    """A fixed copy of everything at the moment of the click. Later changes to the case do not touch it."""
    __tablename__ = "feedback"
    id: Mapped[int] = mapped_column(primary_key=True)
    case_id: Mapped[int] = mapped_column(ForeignKey("cases.id"))
    run_id: Mapped[int]
    case_label: Mapped[str]
    form: Mapped[str]
    regime: Mapped[str]
    engine_version: Mapped[str]
    winman_version: Mapped[str] = mapped_column(default="")
    inputs: Mapped[dict]
    ours: Mapped[dict]
    winman: Mapped[dict]
    differences: Mapped[list]
    note: Mapped[str] = mapped_column(Text, default="")
    status: Mapped[str] = mapped_column(default="new")
    cause: Mapped[str] = mapped_column(default="")
    fixed_in: Mapped[str] = mapped_column(default="")
    at: Mapped[datetime] = mapped_column(default=now)


class Log(Table):
    """What the app did, or what went wrong. It is not tied to the case, so it stays when the case is deleted. See logs/record.py for what it may hold."""
    __tablename__ = "logs"
    id: Mapped[int] = mapped_column(primary_key=True)
    uid: Mapped[str] = mapped_column(unique=True, default=lambda: uuid4().hex)
    at: Mapped[datetime] = mapped_column(default=now)
    level: Mapped[str]  # info, warning, error
    action: Mapped[str]
    case_id: Mapped[int | None]
    document_id: Mapped[int | None]
    seconds: Mapped[float | None]
    status: Mapped[int | None]
    detail: Mapped[dict] = mapped_column(default=dict)
    engine_version: Mapped[str] = mapped_column(default="")
    sent: Mapped[bool] = mapped_column(default=False, index=True)  # copied online


class LogDetail(Table):
    """For development only: the real data behind a log entry, with names, PAN and figures. Written only while LOG_DETAILS=on.
    It is apart from `logs` so that it goes with its case and can be dropped later. Copied online only while LOG_DETAILS_ONLINE=on."""
    __tablename__ = "log_details"
    log_id: Mapped[int] = mapped_column(ForeignKey("logs.id"), primary_key=True)
    case_id: Mapped[int | None] = mapped_column(index=True)
    data: Mapped[dict]
    sent: Mapped[bool] = mapped_column(default=False, index=True)


def _add_new_columns(engine: Engine) -> None:
    """Brings a database made by an earlier version up to date. It only ever adds columns; what is saved stays as it is."""
    with engine.begin() as c:
        for table in Table.metadata.sorted_tables:
            there = {x["name"] for x in inspect(c).get_columns(table.name)}
            for column in table.columns:
                if column.name in there:
                    continue
                kind, name = column.type.compile(engine.dialect), engine.dialect.identifier_preparer.quote(column.name)
                rest = ""
                if not column.nullable:
                    default = column.default.arg if column.default is not None and column.default.is_scalar else None
                    if default is None:
                        raise RuntimeError(f"{table.name}.{column.name} needs a fixed default, as older entries have no value for it")
                    rest = f" NOT NULL DEFAULT {column.type.literal_processor(engine.dialect)(default)}"
                c.execute(text(f"ALTER TABLE {table.name} ADD COLUMN {name} {kind}{rest}"))


def open_database(url: str = DATABASE_URL) -> sessionmaker[Session]:
    if url.startswith("sqlite:///"):
        DATA.mkdir(parents=True, exist_ok=True)
    engine = create_engine(url, connect_args={"check_same_thread": False, "timeout": 30} if url.startswith("sqlite") else {})
    if url.startswith("sqlite"):
        @event.listens_for(engine, "connect")
        def _settings(connection, _):
            connection.execute("PRAGMA foreign_keys=ON")
            connection.execute("PRAGMA journal_mode=WAL")
            connection.execute("PRAGMA secure_delete=ON")
    Table.metadata.create_all(engine)
    _add_new_columns(engine)
    return sessionmaker(engine, expire_on_commit=False)


SessionMaker = open_database()


def session() -> Iterator[Session]:
    with SessionMaker() as s:
        yield s
