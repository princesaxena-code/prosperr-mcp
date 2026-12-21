"""Prosperr MCP server (stdio). Run: python -m prosperr.server"""
from typing import Literal

from mcp.server.fastmcp import FastMCP

from . import engine
from .models import Taxpayer

mcp = FastMCP("prosperr", instructions=(
    "Computes Indian ITR-1 for AY 2026-27 (FY 2025-26). Always use these tools for tax figures; never calculate or "
    "adjust them yourself. Ask the user for missing facts instead of assuming them, especially date of birth, filing "
    "date and the eligibility flags. Do not send names or PAN. Show any issues and warnings to the user."))


@mcp.tool()
def compute_itr1(taxpayer: Taxpayer) -> dict:
    """Compute ITR-1 under both the new and old regime, with every line of the computation."""
    return engine.compute_itr1(taxpayer)


@mcp.tool()
def compare_with_winman(taxpayer: Taxpayer, regime: Literal["new", "old"], winman: dict[str, int]) -> dict:
    """Compare our computation with Winman line by line. `winman` maps line names to Winman's figures, e.g.
    {"gross_total_income": 1200000, "total_income": 1200000, "net_tax": 0, "refund": 5000}. House property loss is negative."""
    return engine.compare_with_winman(taxpayer, regime, winman)


if __name__ == "__main__":
    mcp.run()
