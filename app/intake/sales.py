"""Sales read from the AIS, in the engine's own names."""
import re
from collections import defaultdict

from .money import rupees

FIELDS = {"sale_price": "sale_price", "sale_cost": "cost", "sale_value_2018": "fair_value_2018"}
SALE = re.compile(r"^SFT-0?1[78](?!.*PUR)", re.I)


def listed_sales(values: list, note) -> list[dict]:
    """One entry for each day and term. What was sold in another way is reported, as its kind decides the rate."""
    found: dict[str, dict] = defaultdict(dict)
    stated: dict[str, int] = defaultdict(int)
    for v in values:
        if v.field in FIELDS:
            _, sold_on, term, *_ = v.group.split()
            found[v.group] |= {"kind": "listed_equity", "sold_on": sold_on, "term": term, FIELDS[v.field]: int(v.value)}
        elif SALE.match(v.field):
            stated[v.field] += int(v.value)
    sales = {k: x for k, x in found.items() if "sale_price" in x}
    for code, total in stated.items():
        rest = total - sum(x["sale_price"] for k, x in sales.items() if k.split()[0] == code)
        if rest > max(50, total // 1000):  # the AIS rounds each sale
            note("missing", f"{rupees(rest)} of sales under {code} in the AIS could not be read as shares or equity funds sold on the market. Enter them by hand")
    if sales:
        note("info", f"{len(sales)} sale entr{'y' if len(sales) == 1 else 'ies'} came from the AIS. Compare the cost with the broker's or fund's statement: the AIS can have it wrong, and it leaves out brokerage")
    if sales or stated:
        note("info", "The AIS may not list every sale. Compare it with the capital gains statement of every broker and fund house")
    return sorted(sales.values(), key=lambda x: (x["sold_on"], x["term"]))


def listed_total(values: list) -> str | None:
    """What the AIS lists, to hold against the brokers' statements. None if it lists no sale."""
    total = sum(int(v.value) for v in values if SALE.match(v.field))
    return f"The AIS lists sales of {rupees(total)} in all" if total else None


def long_term_gain(sales: list[dict]) -> int:
    """Before the ₹1.25 lakh that is tax free. Shares held before February 2018 take the higher cost of s.55(2)(ac)."""
    return sum(x["sale_price"] - max(x.get("cost", 0), min(x.get("fair_value_2018", 0), x["sale_price"])) for x in sales if x["term"] == "long")
