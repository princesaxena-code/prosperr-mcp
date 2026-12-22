# Prosperr MCP

Computes ITR-1 for AY 2026-27 (FY 2025-26) under both regimes: original, belated, revised and updated (ITR-U) returns. All tax maths is in `prosperr/`; `server.py` only exposes it.

- `prosperr/rules/ay_2026_27.json`: slabs, limits and dates
- `prosperr/models.py`: taxpayer input
- `prosperr/engine.py`: the public functions; import from here
  - `original.py`, `revised.py`, `updated.py`: one file per kind of return
  - `regime.py`: one regime, from income to net tax and balance
  - `eligibility.py`, `income.py`, `deductions.py`, `tax.py`, `interest.py`: one step of the computation each
  - `comparison.py`: Winman comparison
  - `common.py`: rules file, rounding and dates
- `prosperr/server.py`: MCP tools `compute_itr1`, `compute_revised_return`, `compute_updated_return` and `compare_with_winman`

Setup: `python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt`

Tests: `.venv/bin/python -m pytest`

Covers all ITR-1 income types: salary, up to two houses, other sources, tax-free LTCG u/s 112A and agricultural income
up to Rs 5,000. Works out HRA and all Chapter VI-A limits. The rules were checked against the Income-tax Act, the Finance Act 2026
and the CBDT ITR-1 validation rules (v1.0, 15 May 2026); `sources` in the rules file gives the section for each.

Entered as final eligible amounts: LTA and similar allowances, gratuity, leave encashment, section 89 relief.

Revised returns (s.139(5)): until 31 Mar 2027, with the s.234-I fee after 31 Dec 2026. Updated returns (s.139(8A), 140B):
until 31 Mar 2031, with 25% to 70% additional tax. ITR-U keeps the regime of the earlier return. A revised return
cannot move from the new to the old regime after 31 Jul 2026. Moving from old to new gives a warning: the law is silent.

Not supported: document reading, filing JSON, interest u/s 234D on excess refunds. Loan dates and property values for 80EE,
80EEA and 80EEB are not checked.

Keep client files in `client_data/` (ignored by git). The tools do not accept names or PAN.
