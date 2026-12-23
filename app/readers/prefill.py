"""The prefilled return (JSON) from the e-filing portal. It is exact, so one reading is enough."""
import json

from ..reading.rows import day
from .found import Extract, Found


def recognises(data: dict) -> bool:
    return "personalInfo" in data and ("form26as" in data or "insights" in data)


def pan(data: dict) -> str | None:
    return (data.get("personalInfo") or {}).get("pan")


def dob(data: dict) -> str | None:
    text = (data.get("personalInfo") or {}).get("dob") or ""
    found = day(text[:10]) or day(text)
    return found.isoformat() if found else None


def read(data: dict) -> Extract:
    found, person, insights = [], data.get("personalInfo") or {}, data.get("insights") or {}
    if born := dob(data):
        found.append(Found("date_of_birth", "Date of birth", born, text="personalInfo.dob", kind="date"))
    status = (person.get("filingStatus") or {}).get("residentialStatus")
    known = {"RES": "resident", "NRI": "non_resident", "NOR": "not_ordinarily_resident"}
    if status in known:
        found.append(Found("residence", "Residential status last used", known[status], text="filingStatus.residentialStatus", kind="text",
                           note="Taken from the portal's profile. Check it for this year"))
    if savings := insights.get("intrstFrmSavingBank"):
        found.append(Found("savings_interest_hint", "Savings interest in the prefill", round(savings), text="insights.intrstFrmSavingBank"))
    return Extract(found, [])


def load(data: bytes) -> dict | None:
    try:
        loaded = json.loads(data)
    except (ValueError, UnicodeDecodeError):
        return None
    return loaded if isinstance(loaded, dict) else None
