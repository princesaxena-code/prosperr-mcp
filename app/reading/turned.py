"""Scans that lie on their side or upside down. The turned copy is only in memory, like the file itself."""
import io
import re

import pypdfium2

from .rows import Reading, amount

TURNS = (270, 90, 180)


def turned(data: bytes, password: str, degrees: int) -> bytes:
    pdf = pypdfium2.PdfDocument(data, password=password or None)
    try:
        for page in pdf:
            page.set_rotation((page.get_rotation() + degrees) % 360)
        out = io.BytesIO()
        pdf.save(out, flags=pypdfium2.raw.FPDF_REMOVE_SECURITY)
        return out.getvalue()
    finally:
        pdf.close()


def words_first(reading: Reading) -> bool:
    """On a page the right way up, a row starts with its name and ends with its amounts. Upside down it is the other way round,
    and the sums can still hold."""
    first = last = 0
    for row in reading.rows:
        amounts = [i for i, c in enumerate(row.cells) if amount(c) is not None and "." in c]
        words = [i for i, c in enumerate(row.cells) if len(re.findall(r"[A-Za-z]", c)) > 10]
        if amounts and words:
            first, last = first + (words[0] < amounts[0]), last + (words[-1] > amounts[-1])
    return first > last
