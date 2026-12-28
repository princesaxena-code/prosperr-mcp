"""Fixtures for every test."""
from datetime import date

import pytest

from prosperr.basis import as_on_portal


@pytest.fixture(autouse=True)
def fixed_today(monkeypatch):
    """The review asks about filing dates that have passed. For the tests, today is before all of them."""
    monkeypatch.setattr("prosperr.review.doubts.today", lambda: date(2026, 7, 1))


@pytest.fixture
def portal():
    """The engine as the department's portal works figures out, to compare it with the department's utilities."""
    with as_on_portal():
        yield
