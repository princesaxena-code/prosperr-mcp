"""The made-up cases that can be added to the app to look at."""
import pytest

from samples.__main__ import add
from samples.people import samples

from .test_flow import client  # noqa: F401


@pytest.mark.parametrize("sample", samples(), ids=lambda s: s.label[:8])
def test_each_sample_gives_its_form(client, sample):  # noqa: F811
    state = add(client, sample)
    assert state["errors"] == [] and state["form"]["form"] == sample.form
    assert state["result"]["final"] is sample.finished
    assert next(c for c in client.get("/api/cases").json() if c["id"] == state["id"])["form"] == sample.form  # also before it is final
    assert all(w["adds_up"] is not False for regime in state["workings"].values() for w in regime)
