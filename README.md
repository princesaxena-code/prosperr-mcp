# Prosperr MCP

Computes ITR-1 for AY 2026-27 (FY 2025-26) under both regimes. All tax maths is in `prosperr/engine.py`; the MCP only exposes it.

- `prosperr/rules/ay_2026_27.json`: slabs, limits and dates
- `prosperr/models.py`: taxpayer input
- `prosperr/engine.py`: computation and Winman comparison
- `prosperr/server.py`: MCP tools `compute_itr1` and `compare_with_winman`

Setup: `python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt`

Tests: `.venv/bin/python -m pytest`

Not supported yet: capital gains (including exempt 112A), income above Rs 50 lakh, updated returns, document reading,
filing JSON. `other_eligible_old_regime` amounts (80G, 80DD etc.) are accepted as given, without checking limits.

Keep client files in `client_data/` (ignored by git). The tools do not accept names or PAN.
