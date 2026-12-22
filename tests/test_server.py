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
            rev = await s.call_tool("compute_revised_return", {"taxpayer": person, "revised": {"filing_date": "2027-01-10", "original_regime": "new"}})
            late = {**person, "filing_date": "2027-05-10"}
            upd = await s.call_tool("compute_updated_return", {"taxpayer": late, "updated": {"filing_date": "2027-05-10"}})
            spc = await s.call_tool("compute_special_return", {"taxpayer": late, "special": {
                "filed_under": "142(1)", "filing_date": "2027-05-10", "notice_or_order_date": "2027-04-20", "reply_by": "2027-05-15"}})
            two = await s.call_tool("compute_itr2", {"taxpayer": {"date_of_birth": "1990-06-15", "filing_date": "2026-07-20", "salaries": [{"gross_salary": 5175000}]}})
            itr2 = {"date_of_birth": "1990-06-15", "filing_date": "2026-07-20", "salaries": [{"gross_salary": 2075000}],
                    "sales": [{"kind": "listed_equity", "term": "short", "sale_price": 100000}]}
            revised = {"filing_date": "2027-01-10", "original_regime": "new"}
            rev2 = await s.call_tool("compute_revised_return", {"itr2_taxpayer": itr2, "revised": revised})
            both = await s.call_tool("compute_revised_return", {"taxpayer": person, "itr2_taxpayer": itr2, "revised": revised})
            stay = await s.call_tool("residential_status", {"stay": {
                "days_this_year": 30, "days_in_last_4_years": 100, "days_in_last_7_years": 900, "non_resident_years_in_last_10": 4, "nationality": "citizen"}})
            answers = {"resident_ordinarily": True, "ltcg_112a": 0, "agricultural_income": 0, "house_properties": [], "tds_tcs": 97500, "advance_tax": [],
                       "self_assessment_tax": []}
            seen, confirmed = [], []
            while not seen or not seen[-1]["final"]:  # answer everything with "none" or "correct", then approve the facts
                assert len(seen) < 4
                answered = await s.call_tool("compute_itr1", {"taxpayer": {**person, **answers, "confirmed": confirmed}})
                seen.append(json.loads(answered.content[0].text))
                confirmed += [x["id"] for x in seen[-1]["questions"] + seen[-1]["doubts"]]
            assert [r["final"] for r in seen] == [False, False, True] and "facts" in seen[-1]
            return names, tax, cmp, bad, rev, upd, spc, two, rev2, both, stay
    names, tax, cmp, bad, rev, upd, spc, two, rev2, both, stay = asyncio.run(run())
    assert names == {"compute_itr1", "compute_itr2", "compute_revised_return", "compute_special_return", "compute_updated_return", "compare_with_winman",
                     "residential_status"}
    assert json.loads(tax.content[0].text)["new_regime"]["net_tax"] == 97500
    assert json.loads(cmp.content[0].text)["match"] is True
    assert bad.isError
    assert json.loads(rev.content[0].text)["new_regime"]["fee_234I"] == 5000
    assert json.loads(upd.content[0].text)["computation"]["additional_tax_percent"] == 25
    assert json.loads(spc.content[0].text)["new_regime"]["fee_234F"] == 5000
    assert json.loads(two.content[0].text)["new_regime"]["net_tax"] == 1227200
    assert json.loads(rev2.content[0].text)["new_regime"]["net_tax"] == 228800
    assert both.isError
    assert json.loads(stay.content[0].text)["residence"] == "non_resident"
