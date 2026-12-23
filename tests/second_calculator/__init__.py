"""Second calculations, written from the Act without looking at the engine's code, so that a mistake in one shows up as a difference.

They cover what the official utilities keep in locked macros: slab tax, the 80D split, interest and fees for ITR-1 (`itr1.py`), and the
gain and exemptions on each sale for ITR-2 (`sales.py`). `set_off.py` searches for a cheaper way to use losses than the engine chose; for
the tax on each split it relies on the engine, which the official utility checks. `people.py` makes the ITR-1 taxpayers, many of them right at a limit or a date."""
