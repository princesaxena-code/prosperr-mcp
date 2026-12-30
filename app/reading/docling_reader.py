"""Second reader: Docling, which finds the tables with a layout model instead of ruled lines. It runs on this computer."""
import io
import threading
from functools import lru_cache

from .rows import Reading, Row, clean

_one_at_a_time = threading.Lock()  # the models are shared


@lru_cache(maxsize=4)
def _converter(password: str, scanned: bool):
    from docling.datamodel.backend_options import PdfBackendOptions
    from docling.datamodel.base_models import InputFormat
    from docling.datamodel.pipeline_options import PdfPipelineOptions, TableFormerMode
    from docling.document_converter import DocumentConverter, PdfFormatOption
    options = PdfPipelineOptions(do_ocr=scanned, do_table_structure=True, enable_remote_services=False)
    options.table_structure_options.mode = TableFormerMode.ACCURATE
    backend = PdfBackendOptions(password=password) if password else None
    more = {"backend_options": backend} if backend else {}
    return DocumentConverter(allowed_formats=[InputFormat.PDF], format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=options, **more)})


def read(data: bytes, password: str = "", scanned: bool = False) -> Reading:
    from docling.datamodel.base_models import DocumentStream
    with _one_at_a_time:
        try:
            result = _converter(password, scanned).convert(DocumentStream(name="document.pdf", stream=io.BytesIO(data)))
        finally:
            if password:
                _converter.cache_clear()  # never keep a password
    doc = result.document
    tables = [(t, rows) for t in doc.tables if (rows := _table_rows(t))]
    boxes = [t.prov[0] for t, _ in tables if t.prov]
    blocks = [(*(_place(t.prov[0]) if t.prov else (1, 0)), rows) for t, rows in tables]
    rows = [row for *_, block in sorted(blocks + _loose_rows(doc, boxes), key=lambda b: b[:2]) for row in block]
    lines = [Row(t.prov[0].page_no if t.prov else 1, [clean(t.text)]) for t in doc.texts if t.text.strip()]
    return Reading("docling", rows, lines, len(doc.pages))


def _place(prov) -> tuple[int, float]:
    """Page and top edge: pages count from the bottom, so the top comes first with a minus."""
    return prov.page_no, -max(prov.bbox.t, prov.bbox.b)


def _table_rows(table) -> list[Row]:
    """Empty if the model saw a table but could not take it apart: its text is then loose."""
    rows = []
    for cells in table.data.grid:
        # A cell that spans several columns is repeated in each of them: keep it once.
        seen, out = set(), []
        for c in cells:
            place = (c.start_row_offset_idx, c.start_col_offset_idx)
            out.append("" if place in seen else clean(c.text))
            seen.add(place)
        if any(out):
            rows.append(Row(table.prov[0].page_no if table.prov else 1, out))
    return rows


def _loose_rows(doc, tables: list) -> list[tuple[int, float, list[Row]]]:
    """Text outside the tables, as when a table was not recognised: pieces at the same height make a row, left to right."""
    pieces = []
    for t in doc.texts:
        if t.prov and t.text.strip():
            page, box = t.prov[0].page_no, t.prov[0].bbox
            x, y = (box.l + box.r) / 2, (box.t + box.b) / 2
            if not any(p.page_no == page and p.bbox.l <= x <= p.bbox.r and min(p.bbox.t, p.bbox.b) <= y <= max(p.bbox.t, p.bbox.b) for p in tables):
                pieces.append((page, -y, abs(box.t - box.b), box.l, clean(t.text)))
    rows, current = [], []
    for piece in sorted(pieces):
        if current and (piece[0] != current[0][0] or abs(piece[1] - current[0][1]) > min(piece[2], current[0][2]) / 2):
            rows.append(current)
            current = []
        current.append(piece)
    rows += [current] if current else []
    return [(r[0][0], r[0][1], [Row(r[0][0], [text for *_, text in sorted(r, key=lambda x: x[3])])]) for r in rows if len(r) > 1]


def warm_up() -> None:
    """Loads the models before the first file, as that takes a few seconds."""
    from docling.datamodel.base_models import InputFormat
    with _one_at_a_time:
        _converter("", False).initialize_pipeline(InputFormat.PDF)
