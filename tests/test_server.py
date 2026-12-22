"""Starts the real server from .mcp.json and calls it as a client would."""
import asyncio
import json
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

CONFIG = json.loads((Path(__file__).parent.parent / ".mcp.json").read_text())["mcpServers"]["prosperr"]


def test_tools_over_mcp():
    async def run():
        async with stdio_client(StdioServerParameters(**CONFIG)) as (r, w), ClientSession(r, w) as s:
            await s.initialize()
            names = {t.name for t in (await s.list_tools()).tools}
            person = {"date_of_birth": "1990-06-15", "filing_date": "2026-07-20", "salaries": [{"gross_salary": 1500000}], "ltcg_112a": 100000}
            tax = await s.call_tool("compute_itr1", {"taxpayer": person})
            cmp = await s.call_tool("compare_with_winman", {"taxpayer": person, "regime": "new", "winman": {"net_tax": 97500}})
            bad = await s.call_tool("compute_itr1", {"taxpayer": {**person, "pan": "x"}})
            return names, tax, cmp, bad
    names, tax, cmp, bad = asyncio.run(run())
    assert names == {"compute_itr1", "compare_with_winman"}
    assert json.loads(tax.content[0].text)["new_regime"]["net_tax"] == 97500
    assert json.loads(cmp.content[0].text)["match"] is True
    assert bad.isError
