"""Is everything there that the tax needs? One list, made from what the documents, the questions and the engine already say. No tax rules here.
`needed`: the tax cannot be relied on without it. `advised`: worth adding, but it can also be typed or may not apply. `paper`: to compare figures with."""
from typing import NamedTuple

from ..config import FINANCIAL_YEAR

ONLY_FORM16 = "Tax deducted is from Form 16 only"  # said here by the missing 26AS


class AddedFile(NamedTuple):
    kind: str
    name: str
    source: str
    status: str  # reading, needs_password, done, failed
    problem: str
    fields: frozenset[str]


class Item(NamedTuple):
    state: str  # have, needed, advised, paper
    name: str
    why: str = ""
    go: str = ""  # the step where it is settled


def checklist(files: list[AddedFile], state: dict) -> dict:
    """`state` is what `work` found out about the case."""
    items = [*_files(files), *_documents(files, state), *_facts(state), *_papers(state)]
    needed = sum(i.state == "needed" for i in items)
    final = bool(state["result"] and state["result"]["final"])
    return {"ready": final and not needed, "needed": needed, "advised": sum(i.state == "advised" for i in items), "items": [i._asdict() for i in items]}


def _files(files: list[AddedFile]):
    """Files that were added but do not count yet."""
    for f in files:
        if f.status == "reading":
            yield Item("needed", "A file is still being read", "", "documents")
        elif f.status == "needs_password":
            yield Item("needed", "Password for a locked file", "None of its figures are counted until it is opened", "documents")
        elif f.status == "failed":
            yield Item("needed", "Replace or remove a file that could not be used", f.problem, "documents")
        elif f.problem:
            yield Item("advised", "Figures of a file that could not be read", f.problem, "documents")
        elif f.kind == "form16" and "gross_salary" not in f.fields:
            yield Item("needed", f"Part B of the Form 16 from {f.source}", "The salary is only there, so this job is not in the income yet", "documents")


def _documents(files: list[AddedFile], state: dict):
    read = [f for f in files if f.status == "done" and not f.problem]
    kinds, fields = {f.kind for f in read}, {x for f in read for x in f.fields}
    salary = bool((state.get("inputs") or {}).get("salaries")) or "TDS-192" in fields
    wanted = [("ais", "Annual Information Statement (AIS)", "It lists interest, dividends and sales that are easy to forget, and the department compares the return with it"),
              ("form26as", "Form 26AS", "It shows the tax deducted that the department will give credit for")]
    if salary or "form16" in kinds:
        wanted.insert(0, ("form16", "Form 16 from every employer", "Exemptions, professional tax and the employer's NPS are only there"))
    for kind, name, why in wanted:
        yield Item("have", name) if kind in kinds else Item("advised", name, why, "documents")
    if state["to_confirm"]:
        n = state["to_confirm"]
        yield Item("needed", f"Accept {n} figure{'' if n == 1 else 's'} read from the documents", "Figures are not used until they are accepted", "check")
    elif read:
        yield Item("have", "Figures from the documents accepted")
    for note in state["notes"]:
        if note["level"] == "missing" and not note["text"].startswith(ONLY_FORM16):
            yield Item("advised", note["text"], "", "tax" if state["result"] else "questions")


def _facts(state: dict):
    open_questions = set(state["open_questions"])
    for q in state["questions"]:
        if q["id"] in open_questions:
            yield Item("needed", q["ask"], q["help"], "questions")
    if open_questions:
        return
    yield Item("have", "Questions that decide the form")
    form = state["form"]
    if not form["can_compute"]:
        yield Item("needed", f"The tax for {form['form']}", "This app computes ITR-1 and ITR-2 only", "questions")
    for error in state["errors"]:
        yield Item("needed", "Correct a figure that does not fit", error, "questions")
    if state["sales_missing"]:
        yield Item("needed", "Sales that the AIS does not list", "You said some are still to be added", "questions")
    result = state["result"]
    if not result:
        return
    for issue in [] if result["eligible"] else result["issues"]:
        yield Item("needed", "Something rules this return out", issue, "questions")
    for ask in result["questions"] + result["doubts"]:
        name = "Your approval of the facts" if ask["id"].startswith("approve") else ask["ask"]
        yield Item("needed", name, ask["why"], "questions")
    if not result["questions"] and not result["doubts"]:
        yield Item("have", "Facts the tax rests on, approved")


def _papers(state: dict):
    """Documents the app does not read. Their figures are typed, so it can only say what to compare."""
    inputs, answers = state.get("inputs") or {}, state["answers"]
    if any(h.get("loan_interest") for h in inputs.get("house_properties") or []):
        yield Item("paper", "Home loan interest certificate", f"It must be for {FINANCIAL_YEAR}. If the loan is joint, only this person's share counts")
    if any(s.get("rent_paid") for s in inputs.get("salaries") or []):
        yield Item("paper", "Rent receipts and the landlord's PAN", "The rent must be for the months worked with that employer")
    if answers.get("sold") in ("only_112a", "other"):
        yield Item("paper", "Capital gains statement of every broker and fund house", f"For {FINANCIAL_YEAR}. The AIS can miss sales or have the cost wrong")
    if answers.get("foreign"):
        yield Item("paper", "Papers for income and assets abroad", "Payslips, bank and share statements, and proof of tax paid abroad")
