"""Fixtures for every test."""
from datetime import date

import pytest


@pytest.fixture(autouse=True)
def fixed_today(monkeypatch):
    """The review asks about filing dates that have passed. For the tests, today is before all of them."""
    monkeypatch.setattr("prosperr.review.doubts.today", lambda: date(2026, 7, 1))
