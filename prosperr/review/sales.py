"""Capital gains in ITR-2: values the Act needs that were left out, and entries that look wrong."""
from collections.abc import Iterator
from datetime import date

from ..common import RULES, in_words, to_date
from ..itr2.sales import START_2001, is_long_term
from .case import Ask, Case, not_given, rupees

NO_COST_NEEDED = ("depreciated_asset", "business_undertaking")
# Our own signs of a typing mistake. They are not limits in the law.
PER_SHARE_PRICE = 20  # the 2018 value is under a twentieth of the sale price: perhaps the price of one share
COST_TIMES_PRICE = {"land_or_building": 2, "other_asset": 2}  # a cost this many times the price; for shares and the rest, SHARES_FALL
SHARES_FALL = 5
STAMP_TIMES_PRICE = 3


def _owned_from(s) -> date | None:
    return s.previous_owner_bought_on or s.bought_on


def questions(case: Case) -> Iterator[Ask]:
    if not case.is_itr2:
        return
    as_dividend = RULES["buyback"] == "dividend"
    before_2018 = to_date(RULES["capital_gains"]["fair_value_2018_if_acquired_before"])
    for i, s in enumerate(case.t.sales, 1):
        at, got = f"sales[{i}].", _owned_from(s)
        if s.kind == "land_or_building" and not s.stamp_value and not s.enhanced_compensation and not s.given_to_firm:
            yield Ask(f"stamp_value:{i}", f"What was the stamp duty value of the property sold for {rupees(s.sale_price)}? The sale deed shows it.",
                      "If it is over 110% of the price, tax is on the stamp value (s.50C)", [at + "stamp_value"])
        if s.kind == "unlisted_shares" and not s.fair_value and not s.given_to_firm and not (s.bought_back and as_dividend):
            yield Ask(f"fair_value:{i}", "What was the fair market value of the unlisted shares on the sale date (Rule 11UA)?",
                      "If it is more than the price, tax is on the fair value (s.50CA)", [at + "fair_value"])
        if s.kind == "listed_equity" and is_long_term(s) and not (s.bought_back and as_dividend) and not_given(s, "fair_value_2018") and (got is None or got < before_2018):
            ask = ("What was the highest price on 31 Jan 2018 of the shares sold?" if got else
                   "Were any of these shares or units bought before 1 Feb 2018? If so, enter each of them as its own sale, with its price on 31 Jan 2018.")
            yield Ask(f"price_2018:{i}", ask, "Gains up to that date are not taxed (s.55(2)(ac)), so the tax may be too high now", [at + "fair_value_2018"])
        if s.bought_back and RULES["buyback"] == "capital_gain" and not_given(s, "promoter"):
            yield Ask(f"promoter:{i}", "Was the person a promoter of the company that bought back the shares, or, if it is unlisted, a holder of over 10% of its shares?",
                      "Promoters pay extra tax on a buy-back (s.69(2) of the new Act)", [at + "promoter"])
        if s.given_to_firm and s.kind in ("land_or_building", "unlisted_shares"):
            yield Ask(f"given_to_firm:{i}", f"Is {rupees(s.sale_price)} the amount at which the firm's books record the asset?",
                      "That amount is the price for the tax (s.45(3)). If it is far below the stamp or market value, the department may question it", [at + "sale_price"])
        if not_given(s, "cost") and s.kind not in NO_COST_NEEDED and not s.enhanced_compensation:
            yield Ask(f"cost:{i}", f"What did the asset sold for {rupees(s.sale_price)} cost?", "The whole price is taxed until a cost is given", [at + "cost"])
        if got and got < START_2001 and not_given(s, "fair_value_2001"):
            yield Ask(f"value_2001:{i}", "What was the asset worth on 1 Apr 2001?", "It can be used in place of the older cost, which lowers the gain (s.55(2)(b))",
                      [at + "fair_value_2001"])
    for i, c in enumerate(case.t.crypto_sales, 1):
        if not_given(c, "cost"):
            yield Ask(f"crypto_cost:{i}", f"What did the crypto sold for {rupees(c.sale_price)} cost?", "The whole price is taxed until a cost is given",
                      [f"crypto_sales[{i}].cost"])
    single = [(i, s) for i, s in enumerate(case.t.sales, 1) if s.bought_on and not (s.bought_back and as_dividend) and s.kind not in NO_COST_NEEDED]
    if own := [i for i, s in single if not_given(s, "previous_owner_bought_on")]:
        yield Ask("inherited", f"Was any asset sold (sale {_places(own)}) a gift or an inheritance? If so, when did the earlier owner buy it, and for how much?",
                  "The earlier owner's date and cost are used (s.49(1)). The gain, and whether it is long-term, can change",
                  [f"sales[{i}].previous_owner_bought_on" for i in own])
    large = [i for i, s in single if is_long_term(s) and not_given(s, "reinvestments")
             and (s.kind == "land_or_building" or s.sale_price - s.cost > RULES["ltcg_112a_limit"])]
    if large and any(r["net_tax"] for r in case.usable):
        yield Ask("reinvestment", f"Was any of the money from sale {_places(large)} put into a house in India, or, for land or a building, into NHAI or REC bonds "
                  "within 6 months?", "The gain put there can be exempt (s.54, 54EC, 54F)", [f"sales[{i}].reinvestments" for i in large])


def _places(numbers: list[int]) -> str:
    return ", ".join(map(str, numbers))


def doubts(case: Case) -> Iterator[Ask]:
    if not case.is_itr2:
        return
    for i, c in enumerate(case.t.crypto_sales, 1):
        if c.cost > c.sale_price * SHARES_FALL:
            yield Ask(f"crypto_cost_high:{i}", f"Are the crypto's cost of {rupees(c.cost)} and price of {rupees(c.sale_price)} both right?",
                      "The cost is many times the price", [f"crypto_sales[{i}]"])
    for i, s in enumerate(case.t.sales, 1):
        cost = s.cost + sum(x.amount for x in s.improvements)
        if cost > s.sale_price * COST_TIMES_PRICE.get(s.kind, SHARES_FALL) and not (s.bought_back and RULES["buyback"] == "dividend"):
            yield Ask(f"cost_high:{i}", f"Are the cost of {rupees(cost)} and the sale price of {rupees(s.sale_price)} both right?",
                      "The cost is many times the price, which makes a large loss. A zero may be extra", [f"sales[{i}]"])
        if s.stamp_value > s.sale_price * STAMP_TIMES_PRICE:
            yield Ask(f"stamp_value_high:{i}", f"Are the stamp value of {rupees(s.stamp_value)} and the price of {rupees(s.sale_price)} both right?",
                      "Tax is on the stamp value, which is many times the price", [f"sales[{i}]"])
        since = RULES["capital_gains"]["debt_fund_always_short_term_from"]
        if s.kind == "debt_fund_or_unlisted_bond" and (s.bought_on is None or s.bought_on < to_date(since)):
            yield Ask(f"old_debt_fund:{i}", f"Is the asset sold for {rupees(s.sale_price)} a debt fund bought before {in_words(since)}?",
                      "Such a fund can be long-term, with a lower rate: enter it as other_asset. Market-linked debentures and unlisted bonds are always "
                      "short-term (s.50AA)", [f"sales[{i}]"])
        if not s.fair_value_2018:
            continue
        if s.term:
            yield Ask(f"price_2018_total:{i}", "Is this one share or fund, or a total of several? Enter each one bought before 1 Feb 2018 as its own sale.",
                      "The Act compares cost, sale price and 2018 price for each share. On a total the gain can come out wrong", [f"sales[{i}]"])
        if s.fair_value_2018 * PER_SHARE_PRICE < s.sale_price:
            yield Ask(f"price_2018_low:{i}", f"Is the 2018 price of {rupees(s.fair_value_2018)} for all the shares sold, or for one share?",
                      "It is very small next to the sale price. It must be for the whole quantity", [f"sales[{i}].fair_value_2018"])
