"""First reader: pdfplumber, which goes by the ruled lines and the position of each word."""
import io

import pdfplumber
from pdfminer.pdfdocument import PDFPasswordIncorrect
from pdfplumber.utils.exceptions import PdfminerException

from .rows import Reading, Row, clean


class NeedsPassword(Exception):
    pass


def read(data: bytes, password: str = "") -> Reading:
    try:
        with pdfplumber.open(io.BytesIO(data), password=password) as pdf:
            rows, lines = [], []
            for n, page in enumerate(pdf.pages, 1):
                for table in page.extract_tables():
                    rows += [Row(n, [clean(c) for c in cells]) for cells in table if any(cells)]
                lines += [Row(n, [clean(x)]) for x in (page.extract_text() or "").splitlines() if x.strip()]
            return Reading("pdfplumber", rows, lines, len(pdf.pages))
    except PDFPasswordIncorrect as e:
        raise NeedsPassword from e
    except PdfminerException as e:
        if any(isinstance(x, PDFPasswordIncorrect) for x in (*e.args, e.__cause__, e.__context__)):
            raise NeedsPassword from e
        raise ValueError("This file could not be opened as a PDF") from e
