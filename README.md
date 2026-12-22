# Prosperr MCP

Computes ITR-1 for AY 2026-27 (FY 2025-26) under both regimes. All tax maths is in `prosperr/engine.py`; the MCP only exposes it.

- `prosperr/rules/ay_2026_27.json`: slabs, limits and dates
- `prosperr/models.py`: taxpayer input
- `prosperr/engine.py`: computation and Winman comparison
- `prosperr/server.py`: MCP tools `compute_itr1` and `compare_with_winman`

Setup: `python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt`

Tests: `.venv/bin/python -m pytest`

Covers all ITR-1 income types: salary, up to two houses, other sources, tax-free LTCG u/s 112A and agricultural income
up to Rs 5,000. Works out HRA and all Chapter VI-A limits. Checked against the CBDT ITR-1 validation rules (v1.0, 15 May 2026).

Entered as final eligible amounts: LTA and similar allowances, gratuity, leave encashment, section 89 relief.

Not supported: revised returns, updated returns, document reading, filing JSON. Loan dates and property values for 80EE,
80EEA and 80EEB are not checked.

Keep client files in `client_data/` (ignored by git). The tools do not accept names or PAN.
