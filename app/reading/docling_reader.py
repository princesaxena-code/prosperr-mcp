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
    rows = []
    for table in doc.tables:
        page = table.prov[0].page_no if table.prov else 1
        for cells in table.data.grid:
            # A cell that spans several columns is repeated in each of them: keep it once.
            seen, out = set(), []
            for c in cells:
                place = (c.start_row_offset_idx, c.start_col_offset_idx)
                out.append("" if place in seen else clean(c.text))
                seen.add(place)
            if any(out):
                rows.append(Row(page, out))
    rows += _rows_by_position(doc, {t.prov[0].page_no for t in doc.tables if t.prov})
    lines = [Row(t.prov[0].page_no if t.prov else 1, [clean(t.text)]) for t in doc.texts if t.text.strip()]
    return Reading("docling", rows, lines, len(doc.pages))


def _rows_by_position(doc, pages_with_tables: set[int]) -> list[Row]:
    """On a page where no table was recognised, pieces of text at the same height make a row, left to right."""
    pieces = []
    for t in doc.texts:
        if t.prov and t.text.strip() and t.prov[0].page_no not in pages_with_tables:
            box = t.prov[0].bbox
            pieces.append((t.prov[0].page_no, -(box.t + box.b) / 2, abs(box.t - box.b), box.l, clean(t.text)))
    rows, current = [], []
    for piece in sorted(pieces):
        if current and (piece[0] != current[0][0] or abs(piece[1] - current[0][1]) > min(piece[2], current[0][2]) / 2):
            rows.append(current)
            current = []
        current.append(piece)
    rows += [current] if current else []
    return [Row(r[0][0], [text for *_, text in sorted(r, key=lambda x: x[3])]) for r in rows if len(r) > 1]


def warm_up() -> None:
    """Loads the models before the first file, as that takes a few seconds."""
    from docling.datamodel.base_models import InputFormat
    with _one_at_a_time:
        _converter("", False).initialize_pipeline(InputFormat.PDF)
