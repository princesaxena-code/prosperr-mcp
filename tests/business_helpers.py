"""Shared by the ITR-3 and ITR-4 tests. All names and figures are invented."""
from prosperr.engine import compute_itr3, compute_itr4
from prosperr.itr3.models import Itr3Taxpayer
from prosperr.itr4_models import Itr4Taxpayer

PERSON = {"date_of_birth": "1990-06-15", "filing_date": "2026-07-20"}
NEXT = {"income_year": "2026-27", "filing_date": "2027-07-20"}


def t3(**kw): return Itr3Taxpayer(**{**PERSON, **kw})
def t4(**kw): return Itr4Taxpayer(**{**PERSON, **kw})


def shop(profit=0, kind="business", **kw):
    return {"name": "shop", "kind": kind, "turnover": 5000000, "net_profit": profit, **kw}


def small(turnover, bank=None, cash=0, **kw):
    return {"name": "shop", "turnover": turnover, "received_through_bank": turnover if bank is None else bank, "received_in_cash": cash, **kw}


def regime(result, name="new_regime"):
    assert result["eligible"] or name in result, result["issues"]
    return result[name]


def new3(**kw): return regime(compute_itr3(t3(**kw)))
def old3(**kw): return regime(compute_itr3(t3(**kw)), "old_regime")
def new4(**kw): return regime(compute_itr4(t4(**kw)))
def old4(**kw): return regime(compute_itr4(t4(**kw)), "old_regime")
def issues3(**kw): return " ".join(compute_itr3(t3(**kw))["issues"])
def issues4(**kw): return " ".join(compute_itr4(t4(**kw))["issues"])
def warned(result, text): return any(text in w for w in result["warnings"])
