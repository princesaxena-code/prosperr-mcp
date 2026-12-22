"""Runs the visible cell formulas of the department's ITR-1 Excel utility, without Excel, to compare with our engine.

- `formulas.py`: reads the workbook and evaluates its formulas
- `mapping.py`: types one of our taxpayers into the utility's cells and lines up the results

Its macros are password-protected and are not read. They work out the slab tax, the 80D limits and the interest and
fees, so our own figures are typed into those cells; test_official_figures.py checks slab tax and interest against the
department's website instead.
"""
