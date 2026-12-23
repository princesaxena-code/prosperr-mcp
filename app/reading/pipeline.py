"""Reads one uploaded file, step by step, and records each step so the screen can show it as it happens.
The file itself is only ever in memory: it is never written to disk."""
import hashlib
import hmac
import logging
import threading
from concurrent.futures import ThreadPoolExecutor

from sqlalchemy.orm import Session

from ..config import ASSESSMENT_YEAR, secret
from ..db import Document, DocumentText, Event, ExtractedValue, SessionMaker, TaxCase
from ..readers import NAMES, READERS, ais, form16, form26as, prefill
from . import docling_reader, plumber
from .compare import Compared, compare
from .redact import hide, redact
from .rows import Reading

READER_VERSION = "1"
_files = ThreadPoolExecutor(max_workers=3, thread_name_prefix="file")
_readers = ThreadPoolExecutor(max_workers=6, thread_name_prefix="reader")
_pan_lock = threading.Lock()


class Problem(Exception):
    """Something the user has to know about or fix. The text is shown as it is."""


def fingerprint(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def submit(document_id: int, data: bytes, password: str = "") -> None:
    _files.submit(run, document_id, data, password)


class _Timeline:
    def __init__(self, s: Session, document: Document):
        self.s, self.document, self.lock = s, document, threading.Lock()

    def add(self, step: str, state: str, text: str = "", **detail) -> None:
        with self.lock:
            self.s.add(Event(document_id=self.document.id, step=step, state=state, text=text, detail=detail))
            self.s.commit()


def run(document_id: int, data: bytes, password: str = "", maker=None) -> None:
    with (maker or SessionMaker)() as s:
        document = s.get(Document, document_id)
        if document is None:
            return
        timeline = _Timeline(s, document)
        try:
            _process(s, document, data, password, timeline)
        except plumber.NeedsPassword:
            document.status, document.problem = "needs_password", "That password did not open the file" if password else "This file is locked"
            timeline.add("open", "problem", document.problem)
        except Problem as e:
            _fail(s, document, timeline, str(e))
        except Exception:
            logging.getLogger("app").exception("reading document %s failed", document_id)
            _fail(s, document, timeline, "This file could not be read. Enter its figures by hand")
        s.commit()


def _fail(s: Session, document: Document, timeline: _Timeline, text: str) -> None:
    s.rollback()
    document.status, document.problem = "failed", text
    timeline.add("stop", "problem", text)


def _process(s: Session, document: Document, data: bytes, password: str, timeline: _Timeline) -> None:
    if data[:5] == b"%PDF-":
        kind, pan, year, compared, checks, lines, pages = _pdf(document, data, password, timeline)
    else:
        kind, pan, year, compared, checks, lines, pages = _portal_file(document, data, timeline)
    document.kind, document.pages, document.reader_version = kind, pages, READER_VERSION
    if year and year != ASSESSMENT_YEAR:
        raise Problem(f"This {NAMES[kind]} is for assessment year {year}. Only {ASSESSMENT_YEAR} can be computed")
    _same_person(s, document, pan, timeline)
    if kind == "form16":
        document.source = next((c.found.group for c in compared if c.found.group), "")
        if not document.source or not compared:
            raise Problem("No salary or tax figures were found in this Form 16. Enter them by hand")
    for text in checks:
        timeline.add("sums", "done" if text.passed else "problem", text.text)
    for page, text in lines.items():
        s.add(DocumentText(document_id=document.id, page=page, text=text))
    for c in compared:
        s.add(ExtractedValue(document_id=document.id, field=c.found.field, label=c.found.label, group=hide(c.found.group), kind=c.found.kind, value=str(c.found.value),
                             page=c.found.page, text=hide(c.found.text)[:400], status=c.status, readings=c.readings, note=c.note))
    to_check = sum(c.status == "check" for c in compared)
    document.status = "done"
    if kind in READERS:
        document.problem = "" if compared else "No figures were found in it"
        timeline.add("ready", "done" if compared else "problem", f"{len(compared)} figures read" + (f", {to_check} to check" if to_check else ", all confirmed twice")
                     if compared else document.problem, total=len(compared), to_check=to_check)
    else:
        document.problem = "Recognised, but not read yet. Enter its figures by hand" if kind != "unknown" else "Not a document this app can read yet. Enter its figures by hand"
        timeline.add("ready", "problem", document.problem)


def _pdf(document: Document, data: bytes, password: str, timeline: _Timeline):
    timeline.add("open", "started", "Opening the file")
    first = plumber.read(data, password)
    scanned = len(first.text) < 40 * first.pages
    kind = "unknown" if scanned else _kind(first.text)
    timeline.add("open", "done", f"{first.pages} page{'s' if first.pages != 1 else ''}" + (", scanned" if scanned else ""), pages=first.pages, scanned=scanned)
    if not scanned:
        timeline.add("recognise", "done", NAMES[kind], kind=kind)
        document.kind = kind
        if kind not in READERS:
            return kind, None, None, [], [], _stored([first]), first.pages
    timeline.add("docling", "started", "Reading the scan" if scanned else "Reading the layout")
    second_reading = _readers.submit(docling_reader.read, data, password, scanned)
    extracts = {}
    if not scanned:
        timeline.add("pdfplumber", "started", "Reading the ruled tables")
        extracts["pdfplumber"] = READERS[kind].read(first)
        timeline.add("pdfplumber", "done", f"{len(extracts['pdfplumber'].found)} figures", values=_shown(extracts["pdfplumber"]))
    second: Reading | None = None
    try:
        second = second_reading.result()
    except Exception:
        logging.getLogger("app").exception("docling failed on document %s", document.id)
        if scanned:
            raise Problem("This scan could not be read. Enter its figures by hand") from None
        timeline.add("docling", "problem", "Could not read this file, so every figure needs your check")
    if scanned and second:
        kind = _kind(second.text)
        document.kind = kind
        timeline.add("recognise", "done", NAMES[kind], kind=kind)
        if kind not in READERS:
            return kind, None, None, [], [], _stored([second]), first.pages
    if second:
        extracts["docling"] = READERS[kind].read(second)
        timeline.add("docling", "done", f"{len(extracts['docling'].found)} figures", values=_shown(extracts["docling"]))
    compared, checks = compare(extracts)
    agreed = sum(c.status == "agreed" for c in compared)
    timeline.add("compare", "done", f"{agreed} of {len(compared)} agree", agreed=agreed, total=len(compared), values=[_brief(c) for c in compared])
    main = second if scanned and second else first
    reader = READERS[kind]
    pan = reader.pan(main) or (reader.pan(second) if second else None)
    return kind, pan, reader.year(main.text), compared, checks, _stored([main]), first.pages


def _portal_file(document: Document, data: bytes, timeline: _Timeline):
    timeline.add("open", "started", "Opening the file")
    if loaded := prefill.load(data):
        timeline.add("open", "done", "Data file from the portal")
        kind = "prefill" if prefill.recognises(loaded) else "filed_itr" if "ITR" in loaded else "unknown"
        timeline.add("recognise", "done", NAMES[kind], kind=kind)
        extracts = {"portal file": prefill.read(loaded)} if kind == "prefill" else {}
        pan, year, lines = prefill.pan(loaded) if kind == "prefill" else None, None, {}
    else:
        try:
            text = data.decode("utf-8-sig")
        except UnicodeDecodeError:
            text = data.decode("latin-1")
        if not form26as.recognises(text):
            kind = "ais" if "AIS" in text[:300] else "unknown"
            if kind == "ais":
                raise Problem("The AIS data file from the portal is encrypted. Download the AIS as a PDF instead")
            timeline.add("recognise", "done", NAMES[kind], kind=kind)
            return kind, None, None, [], [], {}, 1
        reading = form26as.from_text(text)
        timeline.add("open", "done", "Text file from the portal")
        timeline.add("recognise", "done", NAMES["form26as"], kind="form26as")
        kind, extracts = "form26as", {"text file": form26as.read(reading)}
        pan, year, lines = form26as.pan(reading), form26as.year(reading.text), _stored([reading])
    if not extracts:
        return kind, pan, year, [], [], lines, 1
    compared, checks = compare(extracts)
    timeline.add("compare", "done", f"{len(compared)} figures, read as data", agreed=sum(c.status != "check" for c in compared), total=len(compared),
                 values=[_brief(c) for c in compared])
    return kind, pan, year, compared, checks, lines, 1


def _kind(text: str) -> str:
    if form16.recognises(text):
        return "form16"
    if ais.recognises(text):
        return "ais"
    if "taxpayer information summary" in text.lower():
        return "tis"
    if form26as.recognises(text):
        return "form26as"
    if any(w in text.lower() for w in ("capital gains statement", "tax p&l", "capital gain account statement", "realised p&l", "realized p&l")):
        return "broker"
    return "unknown"


def _stored(readings: list[Reading]) -> dict[int, str]:
    """The text of each page, without personal details."""
    pages: dict[int, list[str]] = {}
    for reading in readings:
        for row in reading.lines or reading.rows:
            pages.setdefault(row.page, []).append(row.text)
    everything = [(page, line) for page, lines in sorted(pages.items()) for line in lines]
    kept = redact([f"{page}\x1f{line}" for page, line in everything])
    out: dict[int, list[str]] = {}
    page = 1
    for line in kept:
        number, _, text = line.rpartition("\x1f")
        page = int(number) if number else page
        out.setdefault(page, []).append(text)
    return {page: "\n".join(lines) for page, lines in out.items()}


def _same_person(s: Session, document: Document, pan: str | None, timeline: _Timeline) -> None:
    if not pan:
        timeline.add("person", "problem", "No PAN was found, so check that this file belongs to the same person")
        return
    mark = hmac.new(secret(), pan.encode(), hashlib.sha256).hexdigest()
    with _pan_lock:
        case = s.get(TaxCase, document.case_id, populate_existing=True)
        if case.pan_mark and case.pan_mark != mark:
            raise Problem("This file belongs to a different person than the others in this case. Its figures were not used")
        case.pan_mark = mark
        s.commit()
    timeline.add("person", "done", "Same person and year")


def _shown(extract) -> list[dict]:
    return [{"label": f.label, "value": f.value, "kind": f.kind} for f in extract.found][:40]


def _brief(c: Compared) -> dict:
    return {"label": c.found.label, "value": c.found.value, "kind": c.found.kind, "status": c.status, "readings": c.readings}
