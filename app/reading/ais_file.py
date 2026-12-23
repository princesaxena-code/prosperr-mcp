"""The AIS as the portal's JSON file "for AIS Utility". It is encrypted with the taxpayer's PAN and date of birth.
Layout: 32 hex digits (starting block), 32 hex digits (salt), then the data in base64. AES-256-CBC, with the key from PBKDF2-SHA256, 1,000 rounds.
The department does not publish this. It was worked out by others, who agree on it: gist.github.com/theamanbhargava/bded50e43ceec109925198aba9508b96
and github.com/chetanganatra/ITD-Annual-Information-Statement. If a later version of the file changes it, the right password will be refused."""
import base64
import binascii
import json
import re

from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

from .plumber import NeedsPassword
from .rows import Reading, Row, amount, clean

LAYOUT = re.compile(r'"?([0-9a-f]{32})([0-9a-f]{32})([A-Za-z0-9+/]{64,}={0,2})"?', re.I)
MIDDLE = "GQ39%*g"  # the portal puts this between the PAN and the date of birth


def _parts(text: str) -> tuple[bytes, bytes, bytes] | None:
    match = LAYOUT.fullmatch(text.strip())
    if not match:
        return None
    try:
        data = base64.b64decode(match[3], validate=True)
    except binascii.Error:
        return None
    return (bytes.fromhex(match[1]), bytes.fromhex(match[2]), data) if len(data) % 16 == 0 else None


def recognises(text: str) -> bool:
    return _parts(text) is not None


def unlock(text: str, password: str) -> dict:
    """The content of the file. `password` is what the user knows: the PAN, then the date of birth as ddmmyyyy."""
    start, salt, data = _parts(text)
    typed = password.strip()
    for full in dict.fromkeys((typed[:10].lower() + MIDDLE + typed[10:], typed[:10].lower() + typed[10:], typed)) if typed else ():
        key = PBKDF2HMAC(hashes.SHA256(), 32, salt, 1000).derive(full.encode())
        opened = Cipher(algorithms.AES(key), modes.CBC(start)).decryptor()
        unpad = padding.PKCS7(128).unpadder()
        try:
            content = json.loads((unpad.update(opened.update(data) + opened.finalize()) + unpad.finalize()).decode("utf-8-sig"))
            if isinstance(content, str):
                content = json.loads(content)
        except ValueError:  # a wrong password gives noise
            continue
        if isinstance(content, dict):
            return content
    raise NeedsPassword


def reading(content: dict) -> tuple[Reading, int, bool]:
    """The content as the rows of the printed AIS, how many summary rows it has, and whether the taxpayer's feedback changed an amount. Page 1 is about the person, page 2 has the figures."""
    rows: list[Row] = []
    for name in ("metadata", "header", "partA"):
        part = content.get(name) or {}
        labels, data = _labels(part), part.get("columnData") if isinstance(part, dict) else None
        if labels and data:
            rows += [Row(1, [label, value]) for values in _table(labels, data) for label, value in zip(labels, values)]
        elif isinstance(part, dict):
            rows += [Row(1, [_spaced(k), _cell(v)]) for k, v in part.items() if not isinstance(v, (dict, list))]
    summaries, changed = 0, False
    for section in (content.get("partB") or {}).get("sections") or []:
        rows.append(Row(2, [_cell(section.get("title"))]))
        for element in section.get("elements") or []:
            for level in ("l2", "l1") if element.get("l2") or element.get("l1") else (None,):  # l2 is the summary, l1 its details
                table = element if level is None else element.get(level) or {}
                labels, data = _labels(table), table.get("columnData") or []
                values = _table(labels, data)
                if level == "l2":
                    summaries += len(values)
                    changed |= _changed(labels, values)
                    labels, values = _as_printed(labels, values)
                elif labels and "Major Head" in labels and "Financial Year" == labels[0]:  # the printed table starts with a serial number
                    labels, values = ["Sr. No.", *labels], [[str(i), *v] for i, v in enumerate(values, 1)]
                rows += [Row(2, x) for x in ([labels] if labels else []) + values]
    return Reading("AIS file", rows, [], 1), summaries, changed


def _as_printed(labels: list[str], values: list[list[str]]) -> tuple[list[str], list[list[str]]]:
    """The file has more columns than the printed AIS, and the amount is not the last one."""
    wanted = ["Information Code", "Information Description", "Information Source", "Count", "Amount"]
    if not set(wanted) <= set(labels):
        return labels, values
    at = [labels.index(w) for w in wanted]
    return ["Sr. No.", *wanted], [[str(n), *(v[i] if i < len(v) else "" for i in at)] for n, v in enumerate(values, 1)]


def _changed(labels: list[str], values: list[list[str]]) -> bool:
    """`Derived Amount` is the amount after the taxpayer's feedback."""
    if not {"Amount", "Derived Amount"} <= set(labels):
        return False
    a, b = labels.index("Amount"), labels.index("Derived Amount")
    return any(len(v) > b and v[b] and amount(v[a]) != amount(v[b]) for v in values)


def _labels(table) -> list[str]:
    labels = table.get("columnLabel") if isinstance(table, dict) else None
    return [_cell(x.get("name") if isinstance(x, dict) else x) for x in labels or []]


def _table(labels: list[str], data: list) -> list[list[str]]:
    if data and not isinstance(data[0], (list, dict)):
        data = [data]
    return [[_cell(v) for v in (row.values() if isinstance(row, dict) else row)] for row in data]


def _cell(value) -> str:
    if isinstance(value, dict):
        value = value.get("value", value.get("name", ""))
    return clean("" if value is None else value) if not isinstance(value, int) or value else "0"


def _spaced(name: str) -> str:
    """financialYear gives financial Year, as printed."""
    return re.sub(r"(?<=[a-z])(?=[A-Z])", " ", name)
