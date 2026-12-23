"""Doubts about money put into a new house, farm land or bonds, for which the gain on a sale was exempted."""
from collections.abc import Iterator

from ..common import RULES, in_words, to_date
from .case import Ask, Case, rupees

HOUSE = ("54", "54F")


def doubts(case: Case) -> Iterator[Ask]:
    if not case.is_itr2:
        return
    (date_field, filed_on), due = case.filing, to_date(RULES["due_date"])
    entered: dict[tuple, list[int]] = {}
    for i, s in enumerate(case.t.sales, 1):
        here, new = f"sales[{i}]", s.reinvestments
        if unpaid := [x for x in new if x.spent and x.bought_on > filed_on]:
            yield Ask(f"new_asset_after_return:{i}", f"The new asset for sale {i} is dated {in_words(max(x.bought_on for x in unpaid))}, after this return. Was the "
                      f"{rupees(sum(x.spent for x in unpaid))} really paid by {in_words(filed_on)}?",
                      f"Only money spent before the return counts. For a house or farm land, the rest must be in the Capital Gains Account by {in_words(due)} (s.54(2))",
                      [here, date_field])
        deposited = sum(x.deposited for x in new)
        if deposited and filed_on > due:
            yield Ask(f"late_deposit:{i}", f"Was the {rupees(deposited)} for sale {i} put in the Capital Gains Account by {in_words(due)}?",
                      "A later deposit does not count, even if the return is late (s.54(2), 54B(2), 54F(4))", [here, date_field])
        houses = [x for x in new if x.section in HOUSE and x.spent]
        if len({x.bought_on for x in houses}) > 1 and not any(x.two_houses for x in houses):
            yield Ask(f"two_new_houses:{i}", f"The money from sale {i} is entered for new houses of different dates. Is it one house or two?",
                      "Only one new house counts. Section 54 allows two once in a lifetime, for a gain up to Rs 2 crore: set two_houses. Section 54F never does", [here])
        for x in new:
            entered.setdefault(("house" if x.section in HOUSE else x.section, x.spent, x.deposited, x.bought_on), []).append(i)
    if repeated := sorted({i for places in entered.values() if len(places) > 1 for i in places}):
        yield Ask("same_new_asset", f"The same new asset seems to be entered more than once (sale {', '.join(map(str, repeated))}). Is it the same house, land or bonds?",
                  "Its cost was counted in full each time. Enter for each sale only the part of the cost used for that sale", ["sales"])
