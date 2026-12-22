"""One sale typed into the utility's gains sheets: Schedule 112A, and the long-term and short-term land blocks of Schedule CG."""
from decimal import Decimal as D

from prosperr.itr2.sale_models import Sale

from .formulas import Sheet, Workbook
from .functions import number


def _day(d) -> str:
    return d.strftime("%d/%m/%Y")


def listed_share_gain(book: Workbook, s: Sale) -> int:
    """Schedule 112A, first row, with the sale as one unit."""
    sheet = Sheet(book, {f"Schedule 112A!{c}6": v for c, v in {
        "I": 1, "J": s.sale_price, "M": s.cost, "O": s.fair_value_2018, "S": s.transfer_expenses}.items()})
    return int(number(sheet["Schedule 112A!U6"]))


def short_term_land_gain(book: Workbook, s: Sale) -> int:
    sheet = Sheet(book, {f"CG!Q{row}": v for row, v in {
        9: s.sale_price, 10: s.stamp_value, 13: s.cost, 14: sum(i.amount for i in s.improvements), 15: s.transfer_expenses, 18: 0}.items()})
    return int(number(sheet["CG!S19"]))


def long_term_land_gain(book: Workbook, s: Sale) -> tuple[int, int]:
    """(gain, tax ignored u/s 112(1)(a) second proviso). Sums and tax lines that locked macros write follow their labels."""
    cells = {"sheet1.ResidentialStatus1": "RES - Resident", "CG!Q141": _day(s.bought_on), "CG!Q142": _day(s.sold_on),
             "CG!Q144": s.sale_price, "CG!Q145": s.stamp_value, "CG!Q148": s.cost, "CG!Q157": s.transfer_expenses}
    for row, i in enumerate(s.improvements, 152):
        year = i.spent_on.year - (i.spent_on.month < 4)
        cells |= {f"CG!H{row}": i.amount, f"CG!J{row}": f"{year}-{(year + 1) % 100:02d}",
                  f"CG!L{row}": lambda sh, row=row, amount=i.amount: (D(amount) * 376 / number(sh[f"CG!M{row}"])).quantize(D(1), "ROUND_HALF_UP")}
    improved, indexed = sum(i.amount for i in s.improvements), len(s.improvements)
    cells |= {
        "CG!Q158": s.cost + improved + s.transfer_expenses,
        "CG!Q159": lambda sh: number(sh["CG!Q149"]) + sum(number(sh[f"CG!L{r}"]) for r in range(152, 152 + indexed)) + s.transfer_expenses,
        "CG!Q161": lambda sh: number(sh["CG!Q146"]) - number(sh["CG!Q159"]),
        "CG!S170": lambda sh: max(D(0), number(sh["CG!Q161"])),
        "CG!S172": lambda sh: (max(D(0), number(sh["CG!S169"])) * D("12.5") / 100).quantize(D(1), "ROUND_HALF_UP"),
        "CG!S173": lambda sh: (number(sh["CG!S170"]) * 20 / 100).quantize(D(1), "ROUND_HALF_UP")}
    sheet = Sheet(book, cells)
    return int(number(sheet["CG!S169"])), int(number(sheet["CG!S174"]))
