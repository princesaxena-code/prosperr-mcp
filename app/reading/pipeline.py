"""Reads one uploaded file, step by step, and records each step so the screen can show it as it happens.
The file itself is only ever in memory: it is never written to disk."""
import hashlib
import hmac
import logging
import threading
import time
from concurrent.futures import ThreadPoolExecutor

from sqlalchemy.orm import Session

from ..config import secret
from ..db import Document, DocumentText, Event, ExtractedValue, SessionMaker, TaxCase
from ..engine import current_year, in_year
from ..logs.record import write
from ..readers import NAMES, READERS, ais, form16, form26as, prefill
from ..readers.found import Check
from ..readers.years import income_from, year_of
from . import ais_file, docling_reader, plumber
from .compare import Compared, compare
from .redact import hide, redact
from .rows import Reading
from .turned import TURNS, turned, words_first

READER_VERSION = "2"
_files = ThreadPoolExecutor(max_workers=3, thread_name_prefix="file")
_readers = ThreadPoolExecutor(max_workers=6, thread_name_prefix="reader")
_pan_lock = threading.Lock()


class Problem(Exception):
    """Something the user has to know about or fix. The text is shown as it is, and `reason` goes to the logs."""

    def __init__(self, reason: str, text: str):
        super().__init__(text)
        self.reason = reason


def fingerprint(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def submit(document_id: int, data: bytes, password: str = "", name: str = "") -> None:
    _files.submit(run, document_id, data, password, name=name)


class _Timeline:
    def __init__(self, s: Session, document: Document):
        self.s, self.document, self.lock = s, document, threading.Lock()
        self.full: dict = {}  # everything seen, for the detailed logs

    def keep(self, reader: str, reading: Reading | None = None, extract=None) -> None:
        entry = self.full.setdefault(reader, {})
        if reading:
            entry |= {"text": [f"{r.page}: {r.text}" for r in reading.lines], "table_rows": [[r.page, *r.cells] for r in reading.rows]}
        if extract:
            entry |= {"figures": [f._asdict() for f in extract.found], "checks": [c._asdict() for c in extract.checks]}

    def add(self, step: str, state: str, text: str = "", **detail) -> None:
        with self.lock:
            self.s.add(Event(document_id=self.document.id, step=step, state=state, text=text, detail=detail))
            self.s.commit()


def run(document_id: int, data: bytes, password: str = "", maker=None, name: str = "") -> None:
    with (maker or SessionMaker)() as s:
        document = s.get(Document, document_id)
        if document is None:
            return
        timeline, started, reason, error = _Timeline(s, document), time.monotonic(), None, None
        try:
            with in_year(s.get(TaxCase, document.case_id).income_year):
                _process(s, document, data, password, timeline)
        except plumber.NeedsPassword:
            document.status, document.problem = "needs_password", "That password did not open the file" if password else "This file is locked"
            timeline.add("open", "problem", document.problem)
            reason = "wrong_password" if password else "locked"
        except Problem as e:
            reason = e.reason
            _fail(s, document, timeline, str(e))
        except Exception as e:
            logging.getLogger("app").exception("reading document %s failed", document_id)
            reason, error = "crashed", e
            _fail(s, document, timeline, "This file could not be read. Enter its figures by hand")
        s.commit()
        values = document.values
        if reason is None and document.status == "done" and not values:
            reason = "no_figures" if document.kind in READERS else "not_supported"
        write("file_read", "error" if error else "warning" if reason else "info", case_id=document.case_id, document_id=document_id, seconds=time.monotonic() - started,
              error=error, full={"file": name, "problem": document.problem, **timeline.full}, reason=reason, kind=document.kind, pages=document.pages, figures=len(values), to_check=sum(v.status == "check" for v in values))


def _fail(s: Session, document: Document, timeline: _Timeline, text: str) -> None:
    s.rollback()
    document.status, document.problem = "failed", text
    timeline.add("stop", "problem", text)


def _process(s: Session, document: Document, data: bytes, password: str, timeline: _Timeline) -> None:
    if data[:5] == b"%PDF-":
        kind, pan, year, compared, checks, lines, pages = _pdf(document, data, password, timeline)
    else:
        kind, pan, year, compared, checks, lines, pages = _portal_file(document, data, password, timeline)
    document.kind, document.pages, document.reader_version = kind, pages, READER_VERSION
    timeline.full |= {"pan": pan, "year": year, "compared": [c.found._asdict() | {"status": c.status, "readings": c.readings, "note": c.note} for c in compared]}
    ours = int(current_year()[:4])
    if year and income_from(year) != ours:
        raise Problem("other_year", f"This {NAMES[kind]} is for {year if year.startswith('tax') else f'assessment year {year}'}, the income of {_months(income_from(year))}. "
                      f"This return is for {_months(ours)}. On the portal, choose {'financial' if ours < 2026 else 'tax'} year {current_year()}")
    if kind in READERS:
        _same_person(s, document, pan, timeline)
    if kind == "form16":
        document.source = next((c.found.group for c in compared if c.found.group), "")
        if not document.source or not compared:
            raise Problem("no_figures", "No salary or tax figures were found in this Form 16. Enter them by hand")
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
    timeline.keep("pdfplumber", first)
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
        timeline.keep("pdfplumber", extract=extracts["pdfplumber"])
        timeline.add("pdfplumber", "done", f"{len(extracts['pdfplumber'].found)} figures", values=_shown(extracts["pdfplumber"]))
    second: Reading | None = None
    try:
        second = second_reading.result()
        timeline.keep("docling", second)
    except Exception as e:
        logging.getLogger("app").exception("docling failed on document %s", document.id)
        write("reader", "error", case_id=document.case_id, document_id=document.id, error=e, kind=kind, scanned=scanned)
        if scanned:
            raise Problem("bad_scan", "This scan could not be read. Enter its figures by hand") from None
        timeline.add("docling", "problem", "Could not read this file, so every figure needs your check")
    if scanned and second:
        kind, second = _upright(data, password, second, timeline)
        document.kind = kind
        timeline.add("recognise", "done", NAMES[kind], kind=kind)
        if kind not in READERS:
            return kind, None, None, [], [], _stored([second]), first.pages
    if second:
        extracts["docling"] = READERS[kind].read(second)
        timeline.keep("docling", extract=extracts["docling"])
        timeline.add("docling", "done", f"{len(extracts['docling'].found)} figures", values=_shown(extracts["docling"]))
    main = second if scanned and second else first
    year = year_of(main.text)
    compared, checks = compare(_year_stated(extracts, year))
    agreed = sum(c.status == "agreed" for c in compared)
    timeline.add("compare", "done", f"{agreed} of {len(compared)} agree", agreed=agreed, total=len(compared), values=[_brief(c) for c in compared])
    reader = READERS[kind]
    pan = reader.pan(main) or (reader.pan(second) if second else None)
    return kind, pan, year, compared, checks, _stored([main]), first.pages


def _upright(data: bytes, password: str, reading: Reading, timeline: _Timeline) -> tuple[str, Reading]:
    """A scan that gives no sum to check, or has its amounts before their names, may not be the right way up. The way that gives the most is."""
    def seen(r: Reading) -> tuple[int, int, str, Reading]:
        kind = _kind(r.text)
        extract = READERS[kind].read(r) if kind in READERS else None
        return sum(c.passed for c in extract.checks) if extract and words_first(r) else 0, len(extract.found) if extract else 0, kind, r

    best = seen(reading)
    if best[0]:
        return best[2], reading
    timeline.add("docling", "started", "Little could be read, so trying the pages turned")
    for degrees in TURNS:
        now = seen(docling_reader.read(turned(data, password, degrees), "", True))
        best = max(best, now, key=lambda x: x[:2])
        if now[0]:
            break
    timeline.keep("docling", best[3])
    return best[2], best[3]


def _portal_file(document: Document, data: bytes, password: str, timeline: _Timeline):
    timeline.add("open", "started", "Opening the file")
    if loaded := prefill.load(data):
        timeline.full["content"] = loaded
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
        if ais_file.recognises(text):
            document.kind = "ais"
            content = ais_file.unlock(text, password)
            timeline.full["content"] = content
            reading, summaries, changed = ais_file.reading(content)
            timeline.add("open", "done", "Data file from the portal")
            timeline.add("recognise", "done", NAMES["ais"], kind="ais")
            return _compared("ais", {"text file": ais.read_file(reading, summaries, changed)}, ais.pan(reading), year_of(reading.text), _stored([reading]), timeline)
        timeline.full["content"] = text[:500_000]
        if not form26as.recognises(text):
            timeline.add("open", "done", "Unknown format")
            timeline.add("recognise", "problem", NAMES["unknown"], kind="unknown")
            return "unknown", None, None, [], [], {}, 1
        reading = form26as.from_text(text)
        timeline.add("open", "done", "Text file from the portal")
        timeline.add("recognise", "done", NAMES["form26as"], kind="form26as")
        kind, extracts = "form26as", {"text file": form26as.read(reading)}
        pan, year, lines = form26as.pan(reading), year_of(reading.text), _stored([reading])
    if not extracts:
        return kind, pan, year, [], [], lines, 1
    return _compared(kind, extracts, pan, year, lines, timeline)


def _compared(kind: str, extracts: dict, pan: str | None, year: str | None, lines: dict, timeline: _Timeline):
    """A file with one exact reading."""
    compared, checks = compare(extracts if kind == "prefill" else _year_stated(extracts, year))
    timeline.add("compare", "done", f"{len(compared)} figures, read as data", agreed=sum(c.status != "check" for c in compared), total=len(compared),
                 values=[_brief(c) for c in compared])
    return kind, pan, year, compared, checks, lines, 1


def _year_stated(extracts: dict, year: str | None) -> dict:
    """If the year was not found, every figure goes to the user: the document may be for another year."""
    if year:
        return extracts
    return {k: e._replace(checks=[*e.checks, Check("The document states its year", False, tuple({f.field for f in e.found}))]) for k, e in extracts.items()}


def _months(start: int) -> str:
    return f"April {start} to March {start + 1}"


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
            raise Problem("other_person", "This file belongs to a different person than the others in this case. Its figures were not used")
        case.pan_mark = mark
        s.commit()
    timeline.add("person", "done", "Same person and year")


def _shown(extract) -> list[dict]:
    return [{"label": f.label, "value": f.value, "kind": f.kind} for f in extract.found][:40]


def _brief(c: Compared) -> dict:
    return {"label": c.found.label, "value": c.found.value, "kind": c.found.kind, "status": c.status, "readings": c.readings}
