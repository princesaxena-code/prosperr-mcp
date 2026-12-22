"""Prosperr MCP server (stdio). Run: python -m prosperr.server"""
from typing import Literal

from mcp.server.fastmcp import FastMCP

from . import engine
from .itr2.models import Itr2Taxpayer
from .itr2.residence import Stay
from .models import CommonFacts, RevisedReturn, SpecialReturn, Taxpayer, UpdatedReturn

mcp = FastMCP("prosperr", instructions=(
    "Computes Indian ITR-1 and ITR-2 for AY 2026-27 (FY 2025-26): original, belated, revised and updated (ITR-U) returns, and returns filed in "
    "reply to a notice or late with permission. Always use these tools for tax figures; never calculate or adjust them yourself. Ask the user "
    "for missing facts instead of assuming them, especially date of birth, filing date, residential status and the eligibility flags. "
    "Leave out any fact the user has not stated: never send 0, false or an empty list as a guess. A result with `final` false is only a draft. "
    "Put each entry of `questions` and `doubts` to the user in plain words, then call the tool again with the answers in the listed `fields`. If "
    "the user answers 'none' or 'it is correct', send 0, false or an empty list, or add the entry's id to `confirmed`. Entries in `fields` are counted "
    "from 1. An id ends when its figures change, so copy it from the latest result. When nothing else is open, `facts` lists everything the tax rests "
    "on: show the user the whole list, with every 'no' and zero, and add the `approve` id only after they say it is right. Never confirm for the user. "
    "Give a tax figure as the answer only once `final` is true; before that, call it a draft and say what is missing. "
    "Do not send names or PAN. Show any issues and warnings to the user."))

ONE_OF = "Give `taxpayer` for ITR-1 or `itr2_taxpayer` for ITR-2."


def _one(taxpayer: Taxpayer | None, itr2_taxpayer: Itr2Taxpayer | None) -> CommonFacts:
    if (taxpayer is None) == (itr2_taxpayer is None):
        raise ValueError(ONE_OF)
    return taxpayer or itr2_taxpayer


@mcp.tool()
def compute_itr1(taxpayer: Taxpayer) -> dict:
    """Compute an original or belated ITR-1 under both the new and old regime, with every line of the computation."""
    return engine.compute_itr1(taxpayer)


@mcp.tool()
def compute_itr2(taxpayer: Itr2Taxpayer) -> dict:
    """Compute an original or belated ITR-2 under both regimes, for an individual or Hindu undivided family without business
    income: capital gains, crypto, losses, winnings, gifts, income of a child or spouse, pass-through income, foreign income and
    non-residents. Losses are set off in the order that gives the lowest tax. `schedules_to_fill` lists what else the return
    needs. If the person spent time abroad, call residential_status first."""
    return engine.compute_itr2(taxpayer)


@mcp.tool()
def residential_status(stay: Stay) -> dict:
    """Work out whether a person or family is resident, not ordinarily resident or non-resident for the year (s.6), and which
    income is then taxed in India. Use the answer as `residence` in compute_itr2."""
    return engine.residential_status(stay)


@mcp.tool()
def compute_revised_return(revised: RevisedReturn, taxpayer: Taxpayer | None = None, itr2_taxpayer: Itr2Taxpayer | None = None) -> dict:
    """Compute a revised return u/s 139(5), allowed until 31 Mar 2027 (fee u/s 234-I after 31 Dec 2026). Give `taxpayer` for
    ITR-1 or `itr2_taxpayer` for ITR-2, with the corrected figures for the whole year, not just the changes."""
    return engine.compute_revised_return(_one(taxpayer, itr2_taxpayer), revised)


@mcp.tool()
def compute_special_return(special: SpecialReturn, taxpayer: Taxpayer | None = None, itr2_taxpayer: Itr2Taxpayer | None = None) -> dict:
    """Compute a return filed in reply to a notice u/s 142(1), 148 or 139(9) (defective return), or after 31 Dec 2026 with
    permission u/s 119(2)(b). Give `taxpayer` for ITR-1 or `itr2_taxpayer` for ITR-2, with the figures for the whole year. A
    person who got a s.148 notice may instead be able to file an updated return: see compute_updated_return."""
    return engine.compute_special_return(_one(taxpayer, itr2_taxpayer), special)


@mcp.tool()
def compute_updated_return(updated: UpdatedReturn, taxpayer: Taxpayer | None = None, itr2_taxpayer: Itr2Taxpayer | None = None) -> dict:
    """Compute tax on an updated return (ITR-U) u/s 139(8A) and 140B, with additional tax of 25% to 70%. Give `taxpayer` for
    ITR-1 or `itr2_taxpayer` for ITR-2, with the corrected figures for the whole year. Only for paying more tax or reducing a
    loss, once a belated or revised return is no longer possible."""
    return engine.compute_updated_return(_one(taxpayer, itr2_taxpayer), updated)


@mcp.tool()
def compare_with_winman(taxpayer: Taxpayer, regime: Literal["new", "old"], winman: dict[str, int],
                        revised: RevisedReturn | None = None, updated: UpdatedReturn | None = None) -> dict:
    """Compare our ITR-1 computation with Winman line by line. `winman` maps line names to Winman's figures, e.g.
    {"gross_total_income": 1200000, "total_income": 1200000, "net_tax": 0, "refund": 5000}. House property loss is negative.
    Give `revised` or `updated` to compare that kind of return instead of the original."""
    return engine.compare_with_winman(taxpayer, regime, winman, revised, updated)


if __name__ == "__main__":
    mcp.run()
