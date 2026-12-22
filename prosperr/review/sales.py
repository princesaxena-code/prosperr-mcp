"""Capital gains in ITR-2: values the Act needs that were left out, and entries that look wrong."""
from collections.abc import Iterator
from datetime import date

from ..common import RULES, to_date
from ..itr2.sales import START_2001, is_long_term
from .case import Ask, Case, not_given, rupees
from .doubts import repeated

NO_COST_NEEDED = ("depreciated_asset", "business_undertaking")
PER_SHARE_PRICE = 20  # our own sign that a price is for one share: the 2018 value is under a twentieth of the sale price


def _owned_from(s) -> date | None:
    return s.previous_owner_bought_on or s.bought_on


def questions(case: Case) -> Iterator[Ask]:
    if not case.is_itr2:
        return
    before_2018 = to_date(RULES["capital_gains"]["fair_value_2018_if_acquired_before"])
    for i, s in enumerate(case.t.sales, 1):
        at, got = f"sales[{i}].", _owned_from(s)
        if s.kind == "land_or_building" and not s.stamp_value and not s.enhanced_compensation:
            yield Ask(f"stamp_value:{i}", f"What was the stamp duty value of the property sold for {rupees(s.sale_price)}? The sale deed shows it.",
                      "If it is over 110% of the price, tax is on the stamp value (s.50C)", [at + "stamp_value"])
        if s.kind == "unlisted_shares" and not s.fair_value and not s.bought_back:
            yield Ask(f"fair_value:{i}", "What was the fair market value of the unlisted shares on the sale date (Rule 11UA)?",
                      "If it is more than the price, tax is on the fair value (s.50CA)", [at + "fair_value"])
        if s.kind == "listed_equity" and is_long_term(s) and not s.bought_back and not_given(s, "fair_value_2018") and (got is None or got < before_2018):
            ask = ("What was the highest price on 31 Jan 2018 of the shares sold?" if got else
                   "Were any of these shares or units bought before 1 Feb 2018? If so, enter each of them as its own sale, with its price on 31 Jan 2018.")
            yield Ask(f"price_2018:{i}", ask, "Gains up to that date are not taxed (s.55(2)(ac)), so the tax may be too high now", [at + "fair_value_2018"])
        if not_given(s, "cost") and s.kind not in NO_COST_NEEDED and not s.enhanced_compensation:
            yield Ask(f"cost:{i}", f"What did the asset sold for {rupees(s.sale_price)} cost?", "The whole price is taxed until a cost is given", [at + "cost"])
        if got and got < START_2001 and not_given(s, "fair_value_2001"):
            yield Ask(f"value_2001:{i}", "What was the asset worth on 1 Apr 2001?", "It can be used in place of the older cost, which lowers the gain (s.55(2)(b))",
                      [at + "fair_value_2001"])
    for i, c in enumerate(case.t.crypto_sales, 1):
        if not_given(c, "cost"):
            yield Ask(f"crypto_cost:{i}", f"What did the crypto sold for {rupees(c.sale_price)} cost?", "The whole price is taxed until a cost is given",
                      [f"crypto_sales[{i}].cost"])
    land = [i for i, s in enumerate(case.t.sales, 1) if s.kind == "land_or_building" and is_long_term(s) and not_given(s, "reinvestments")]
    if land and any(r["net_tax"] for r in case.usable):
        yield Ask("reinvestment", "Was any of the money from the property put into another house, or into NHAI or REC bonds within 6 months?",
                  "The gain put there can be exempt (s.54, 54EC, 54F)", [f"sales[{i}].reinvestments" for i in land])


def doubts(case: Case) -> Iterator[Ask]:
    if not case.is_itr2:
        return
    for name, entries in (("sales", case.t.sales), ("crypto_sales", case.t.crypto_sales)):
        if places := repeated(entries):
            yield Ask(f"repeated_{name}", f"The same sale seems to be entered twice (entry {', '.join(map(str, places))}). Are they really separate?",
                      "Every figure is the same, and both are counted", [name])
    for i, s in enumerate(case.t.sales, 1):
        if not s.fair_value_2018:
            continue
        if s.term:
            yield Ask(f"price_2018_total:{i}", "Is this one share or fund, or a total of several? Enter each one bought before 1 Feb 2018 as its own sale.",
                      "The Act compares cost, sale price and 2018 price for each share. On a total the gain can come out wrong", [f"sales[{i}]"])
        if s.fair_value_2018 * PER_SHARE_PRICE < s.sale_price:
            yield Ask(f"price_2018_low:{i}", f"Is the 2018 price of {rupees(s.fair_value_2018)} for all the shares sold, or for one share?",
                      "It is very small next to the sale price. It must be for the whole quantity", [f"sales[{i}].fair_value_2018"])
