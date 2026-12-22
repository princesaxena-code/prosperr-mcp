"""Entries that look like the same thing entered twice, even if a detail differs."""
from collections.abc import Callable, Iterator

from .case import Ask, Case, rupees

# For each list: what an entry is called, and the figures that would hardly be equal in two separate entries. None if it has no such figure.
SAME: dict[str, tuple[str, Callable]] = {
    "salaries": ("Form 16", lambda s: s.gross_salary or None),
    "house_properties": ("house", lambda h: (h.kind, h.annual_rent, h.loan_interest) if h.annual_rent or h.loan_interest else None),
    "advance_tax": ("advance tax challan", lambda p: (p.paid_on, p.amount)),
    "self_assessment_tax": ("tax challan", lambda p: (p.paid_on, p.amount)),
    "sales": ("sale", lambda s: (s.kind, s.sold_on, s.term, s.sale_price, s.cost)),
    "crypto_sales": ("crypto sale", lambda c: (c.sale_price, c.cost)),
}
INTEREST_AND_THE_LIKE = {"savings_interest": "savings interest", "deposit_interest": "deposit interest", "dividend": "dividend",
                         "family_pension": "family pension", "other": "other income"}


def doubts(case: Case) -> Iterator[Ask]:
    for name, (what, figures) in SAME.items():
        seen, places = [], []
        for i, entry in enumerate(getattr(case.t, name, []), 1):
            key = figures(entry)
            if key is not None and key in seen:
                places.append(str(i))
            seen.append(key)
        if places:
            yield Ask(f"repeated_{name}", f"The same {what} seems to be entered twice (entry {', '.join(places)}). Are they really separate?",
                      "The main figures are the same, and both are counted", [name])
    by_amount: dict[int, list[str]] = {}
    for name in INTEREST_AND_THE_LIKE:
        by_amount.setdefault(getattr(case.t.other_sources, name), []).append(name)
    for amount, names in by_amount.items():
        if amount and len(names) > 1:
            yield Ask("repeated_income", f"{rupees(amount)} is entered as {' and as '.join(INTEREST_AND_THE_LIKE[n] for n in names)}. Is it the same money?",
                      "Both are taxed. AIS, TIS and Form 26AS can show one receipt under different names", [f"other_sources.{n}" for n in names])
            return
