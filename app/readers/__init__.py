"""One reader per document type. Each turns what a PDF reader saw into named figures. No tax maths here."""
from . import ais, form16, form26as, prefill

READERS = {"form16": form16, "form26as": form26as, "ais": ais, "prefill": prefill}
NAMES = {"form16": "Form 16", "form26as": "Form 26AS", "ais": "Annual Information Statement", "prefill": "Prefilled return",
         "tis": "Taxpayer Information Summary", "filed_itr": "Filed return", "broker": "Broker or fund statement", "unknown": "Not recognised"}
