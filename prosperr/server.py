"""Prosperr MCP server (stdio). Run: python -m prosperr.server"""
from typing import Literal

from mcp.server.fastmcp import FastMCP

from . import engine
from .itr2.models import Itr2Taxpayer
from .models import RevisedReturn, SpecialReturn, Taxpayer, UpdatedReturn

mcp = FastMCP("prosperr", instructions=(
    "Computes Indian ITR-1 for AY 2026-27 (FY 2025-26): original, belated, revised and updated (ITR-U) returns, and returns filed in reply to a notice or late with permission. "
    "Also computes part of ITR-2 (original or belated). Always use these tools for tax figures; never calculate or adjust them yourself. Ask the user for missing facts instead of assuming them, especially date of birth, filing "
    "date and the eligibility flags. Do not send names or PAN. Show any issues and warnings to the user."))


@mcp.tool()
def compute_itr1(taxpayer: Taxpayer) -> dict:
    """Compute an original or belated ITR-1 under both the new and old regime, with every line of the computation."""
    return engine.compute_itr1(taxpayer)


@mcp.tool()
def compute_itr2(taxpayer: Itr2Taxpayer) -> dict:
    """Compute an original or belated ITR-2 under both regimes: income above Rs 50 lakh, more than two houses, agricultural
    income above Rs 5,000, and people who cannot use ITR-1 because they are a company director or hold unlisted shares.
    Capital gains and the other items in `items_not_covered` are refused for now: ask about each of them first."""
    return engine.compute_itr2(taxpayer)


@mcp.tool()
def compute_revised_return(taxpayer: Taxpayer, revised: RevisedReturn) -> dict:
    """Compute a revised ITR-1 u/s 139(5), allowed until 31 Mar 2027 (fee u/s 234-I after 31 Dec 2026). `taxpayer` holds
    the corrected figures for the whole year, not just the changes."""
    return engine.compute_revised_return(taxpayer, revised)


@mcp.tool()
def compute_special_return(taxpayer: Taxpayer, special: SpecialReturn) -> dict:
    """Compute a return filed in reply to a notice u/s 142(1), 148 or 139(9) (defective return), or after 31 Dec 2026 with
    permission u/s 119(2)(b). `taxpayer` holds the figures for the whole year. A person who got a s.148 notice may instead
    be able to file an updated return: see compute_updated_return."""
    return engine.compute_special_return(taxpayer, special)


@mcp.tool()
def compute_updated_return(taxpayer: Taxpayer, updated: UpdatedReturn) -> dict:
    """Compute tax on an updated return (ITR-U) u/s 139(8A) and 140B, with additional tax of 25% to 70%. `taxpayer` holds the
    corrected figures for the whole year. Only for paying more tax, once a belated or revised return is no longer possible."""
    return engine.compute_updated_return(taxpayer, updated)


@mcp.tool()
def compare_with_winman(taxpayer: Taxpayer, regime: Literal["new", "old"], winman: dict[str, int],
                        revised: RevisedReturn | None = None, updated: UpdatedReturn | None = None) -> dict:
    """Compare our computation with Winman line by line. `winman` maps line names to Winman's figures, e.g.
    {"gross_total_income": 1200000, "total_income": 1200000, "net_tax": 0, "refund": 5000}. House property loss is negative.
    Give `revised` or `updated` to compare that kind of return instead of the original."""
    return engine.compare_with_winman(taxpayer, regime, winman, revised, updated)


if __name__ == "__main__":
    mcp.run()
