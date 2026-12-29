"""Adds the made-up cases to the app: .venv/bin/python -m samples. A case that is already there is left alone."""
import time

from fastapi.testclient import TestClient

from app.api.main import app

from .people import NOTHING_ELSE, Sample, samples


def add(client, sample: Sample) -> dict:
    """Goes through the case as a user would: add files, accept figures, answer, type the rest, confirm."""
    def call(method: str, path: str = "", **body) -> dict:
        r = client.request(method, f"/api/cases{path}", **body)
        if r.status_code != 200:
            raise RuntimeError(f"{sample.label}: {method} {path}: {r.text}")
        return r.json()
    case = f"/{call('POST', json={'label': sample.label, 'income_year': sample.income_year})['id']}"
    for name, content, password in sample.files:
        call("POST", f"{case}/documents", files={"file": (name, content)}, data={"password": password})
    state = call("GET", case)
    for _ in range(600):
        if all(x["status"] != "reading" for x in state["documents"]):
            break
        time.sleep(0.2)
        state = call("GET", case)
    if unread := [x["problem"] for x in state["documents"] if x["status"] != "done"]:
        raise RuntimeError(f"{sample.label}: {unread}")
    if ids := [v["id"] for x in state["documents"] for v in x["values"]]:
        call("POST", f"{case}/values", json={"ids": ids})
    for question, value in {**NOTHING_ELSE, **sample.answers}.items():
        call("PUT", f"{case}/answers/{question}", json={"value": value})
    state = call("POST", f"{case}/edits", json=[{"path": p, "value": v} for p, v in sample.typed.items()])
    for _ in range(12 if sample.finished else 0):
        result = state["result"]
        if state["errors"] or result["final"]:
            break
        asked = [q for q in result["questions"] if not q["id"].startswith("approve")]
        if fields := [f for q in asked for f in q["inputs"]]:
            none = [f["path"] for f in fields if f["can_be_none"]]  # a field without a "none", such as basic pay, is in `typed`
            if not none:
                raise RuntimeError(f"{sample.label}: needs {[f['path'] for f in fields]}")
            state = call("POST", f"{case}/edits", json=[{"path": path, "none": True} for path in none])
        else:
            state = call("POST", f"{case}/confirm", json={"ids": [x["id"] for x in result["questions"] + result["doubts"]]})
    return state


def main() -> None:
    client = TestClient(app)
    there = {c["label"] for c in client.get("/api/cases").json()}
    for sample in reversed(samples()):  # the list shows the newest first
        if sample.label in there:
            print(f"Already there  {sample.label}")
            continue
        state = add(client, sample)
        print(f"Added          {sample.label}: {state['form']['form']}, {'final' if state['result'] and state['result']['final'] else 'not finished'}", *state["errors"])


if __name__ == "__main__":
    main()
