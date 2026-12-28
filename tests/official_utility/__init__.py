"""Runs the visible cell formulas of the department's ITR-1 and ITR-2 Excel utilities, without Excel, to compare with our engine.

- `formulas.py`, `functions.py`: read the workbook and evaluate its formulas
- `mapping.py` (ITR-1), `itr2.py`: type one of our taxpayers into the utility's cells and line up the results
- `offline.js`, `offline.py`, `offline_itr1.py`, `offline_itr2.py`: the same for the newer offline utility, whose formulas are all readable

The Excel macros are password-protected and are not read. They work out the slab tax, the 80D limits and the interest and
fees, so our own figures are typed into those cells; test_official_figures.py checks slab tax and interest against the
department's website instead.
"""
