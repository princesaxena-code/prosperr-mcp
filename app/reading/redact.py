"""Takes personal details out of a document's text before it is stored."""
import re

# A scan can put spaces inside a PAN.
HIDDEN = [(re.compile(p, re.I if i else 0), by) for i, (p, by) in enumerate([
    (r"\b[A-Z]{5} ?\d{4} ?[A-Z]\b", "[PAN]"),
    (r"[\w.+-]+@[\w-]+\.[\w.]+", "[email]"),
    (r"\b(?:\d{4}[ -]?){2}\d{4}\b|\b[X*]{4,8}[ -]?[X*]{0,4}[ -]?\d{4}\b", "[number]"),
    (r"(?:\+91[ -]?)?\b[6-9]\d{9}\b", "[phone]"),
    (r"\b\d{11,18}\b", "[number]"),
])]
# Lines between these hold names and addresses, so they are left out whole.
BLOCKS = [(re.compile(a, re.I), re.compile(b, re.I)) for a, b in [
    (r"name and address of the employ", r"PAN of the Deductor|assessment year|CIT \(TDS\)"),
    (r"part\s*a\b.*general information", r"part\s*b"),
    (r"File Creation Date|Name of Assessee", r"PART\s*-?\s*I\b"),
    (r"\bverification\b", r"annexure|part\s*b\b|form\s*no"),
]]
NAMED = re.compile(r"(name of (the )?(assessee|employee|taxpayer)|\baddress\b|son/daughter of|date of birth)", re.I)


def hide(text: str) -> str:
    for pattern, by in HIDDEN:
        text = pattern.sub(by, text)
    return text


def redact(lines: list[str]) -> list[str]:
    out, until = [], None
    for line in lines:
        if until:
            if not until.search(line):
                continue
            until = None
        started = next((end for start, end in BLOCKS if start.search(line)), None)
        if started:
            until = None if started.search(line) else started
            out.append("[personal details removed]")
        elif not NAMED.search(line):
            out.append(hide(line))
    return out
