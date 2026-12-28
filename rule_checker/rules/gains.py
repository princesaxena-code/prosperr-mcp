"""Capital gains and crypto."""
from prosperr.common import RULES

from .base import ORDINARY, SOLD, Rule, interest, itr2, sale

S = RULES["sources"]["capital_gains"]
ASSETS = {"listed_shares": "listed_equity", "land": "land_or_building", "unlisted_shares": "unlisted_shares", "gold": "other_asset", "listed_bonds": "listed_security",
          "unlisted_bonds": "debt_fund_or_unlisted_bond", "debt_fund": "debt_fund_or_unlisted_bond", "business_undertaking": "business_undertaking"}


def _gain(**facts) -> dict:
    return itr2("new", sales=[facts], **interest(2000000))


def _exempt(gain: int, x: dict, **facts) -> int:
    lines = _gain(**sale("land_or_building", gain, **facts), reinvestments=[x])["capital_gains"]["sales"]
    return sum(lines[0]["exemptions"].values())


def _term(asset, bought_on, sold_on, donor_bought_on):
    facts = dict(kind=ASSETS[asset], sale_price=100000, cost=50000, bought_on=bought_on, sold_on=sold_on)
    if donor_bought_on:
        facts["previous_owner_bought_on"] = donor_bought_on
    return _gain(**facts)["capital_gains"]["sales"][0]["term"]


def _old_land(bought_on, cost, value_on_1_april_2001, sale_price):
    land = sale("land_or_building", sale_price, cost=cost, bought_on=bought_on, fair_value_2001=value_on_1_april_2001 if bought_on < "2001-04-01" else 0)
    return _gain(**land)["tax_at_special_rates"].get("long_term_112", {"tax": 0})["tax"]


def _sale_value(asset, price, official_value):
    if asset == "land":
        facts = sale("land_or_building", price, stamp_value=official_value)
    else:
        facts = sale("unlisted_shares", price, fair_value=official_value)
    return _gain(**facts)["capital_gains"]["sales"][0]["sale_value"]


def _new_house(gain, how, new_house_on, spent, deposited, houses_bought):
    x = dict(section="54", spent=spent, deposited=deposited, constructed=how == "built", two_houses=houses_bought == 2, bought_on=new_house_on if spent else None)
    return _exempt(gain, x, residential_house=True)


def _house_from_other_asset(sale_price, cost, spent, bought_on, other_houses_owned):
    x = dict(section="54F", spent=spent, bought_on=bought_on, owned_more_than_one_house=other_houses_owned > 1)
    return _gain(**sale("other_asset", sale_price, cost=cost), reinvestments=[x])["capital_gains"]["sales"][0]["exemptions"].get("54F", 0)


def _farm_land(gain, used_for_farming_two_years, land_bought_on, spent):
    return _exempt(gain, dict(section="54B", spent=spent, bought_on=land_bought_on), farm_land_used_two_years=used_for_farming_two_years)


def _crypto(price_1, cost_1, price_2, cost_2, exchange_fees):
    r = itr2("new", crypto_sales=[dict(sale_price=price_1, cost=cost_1), dict(sale_price=price_2, cost=cost_2)], **interest(2000000))
    return r["tax_at_special_rates"].get("crypto", {"tax": 0})["tax"]


GAINS = [
    Rule("holding_period", "ITR-2", "Short-term or long-term", "A resident sold a capital asset. Is it a short-term or a long-term capital asset? Listed shares and bonds were sold on a stock exchange; the debt fund has over 90% of its money in bonds; "
         "the business undertaking was sold as a slump sale. If someone gave the asset to the person as a gift, `donor_bought_on` is when the giver bought it.",
         {"asset": ", ".join(ASSETS), "bought_on": "date the person got it, YYYY-MM-DD; for debt_fund on or after 2023-04-01", "sold_on": "date of sale, YYYY-MM-DD, from 2025-04-01 to 2026-03-31",
          "donor_bought_on": "null, or for a gift the date the giver bought it, YYYY-MM-DD"}, "short or long", _term, S),
    Rule("old_land", "ITR-2", "Tax on land bought long ago", f"{ORDINARY} Land was sold on 1 August 2025 without selling costs or improvements. The only other income is interest of Rs 20,00,000. How much income-tax is due on the gain itself, before surcharge and cess? "
         "For the cost inflation index use the notification in the folder.", {"bought_on": "date of purchase, YYYY-MM-DD, from 1990 to 2025-07", "cost": "price paid", "value_on_1_april_2001": "fair market value (and stamp value) on 1 April 2001; 0 if bought later",
         "sale_price": "sale price, also the value for stamp duty; choose cases with a long-term gain, not a loss"}, "income-tax on the gain, in rupees", _old_land, S),
    Rule("sale_value", "ITR-2", "Price replaced by the official value", "A resident sold land, or shares of a company not listed on any stock exchange, in August 2025. Agreement and transfer were on the same day. What is the full value of consideration?",
         {"asset": "land or unlisted_shares", "price": "price received", "official_value": "for land the value for stamp duty, for shares the fair market value under the Rules"}, "amount in rupees", _sale_value, "s.50C, 50CA"),
    Rule("new_house", "ITR-2", "Exemption when a house is replaced", "A resident individual sold a house on 1 August 2025, held since 2015 and with a cost of nil, and filed the return on 20 July 2026. How much of the gain is exempt under section 54? The person never used the option of two houses before.",
         {"gain": "long-term gain in rupees", "how": "bought or built", "new_house_on": "date the new house was bought or its construction finished, YYYY-MM-DD", "spent": "spent on the new house in India by the date of the return; 0 if none yet",
          "deposited": "put in the Capital Gains Account Scheme on 10 July 2026 for the rest", "houses_bought": "number of new houses the money went into, 1 or 2"}, "exempt gain in rupees", _new_house, S),
    Rule("house_from_other_asset", "ITR-2", "Exemption when gold is sold for a house", "A resident individual sold gold on 1 August 2025, held since 2015, without selling costs, and bought one house in India. Nothing was put in the Capital Gains Account Scheme. How much of the gain is exempt under section 54F?",
         {"sale_price": "price of the gold", "cost": "its cost", "spent": "price of the new house, paid by the date of the return", "bought_on": "date the new house was bought, YYYY-MM-DD", "other_houses_owned": "houses owned on 1 August 2025, other than the new one"},
         "exempt gain in rupees", _house_from_other_asset, S),
    Rule("farm_land", "ITR-2", "Exemption when farm land is replaced", "A resident individual sold land inside a city on 1 August 2025, held since 2015, and bought other land for farming. How much of the gain is exempt under section 54B?",
         {"gain": "long-term gain in rupees", "used_for_farming_two_years": "true if the person or a parent farmed the land sold in the two years before the sale", "land_bought_on": "date the new land was bought, YYYY-MM-DD, by 2026-07-01 or after 2027-07-01",
          "spent": "price of the new land"}, "exempt gain in rupees", _farm_land, S),
    Rule("crypto", "ITR-2", "Crypto", f"{ORDINARY} The person sold two different crypto-currencies in the year. The only other income is interest of Rs 20,00,000. How much income-tax is due on the crypto, before surcharge and cess?",
         {"price_1": "price of the first", "cost_1": "purchase price of the first", "price_2": "price of the second", "cost_2": "purchase price of the second", "exchange_fees": "fees paid to the exchange for the sales"},
         "income-tax in rupees", _crypto, S),
]
