"""Setting off losses, and carrying them forward."""
from prosperr.common import RULES

from .base import OLD, ORDINARY, REGIME, RESIDENT, SOLD, Fixed, Rule, interest, itr2, sale

S = RULES["sources"]["losses"]
LOSS, INCOME = 100000, 1000000
SHARE = dict(kind="listed_equity", sold_on=SOLD)


def _share(result: int, long: bool) -> dict:
    return SHARE | dict(bought_on="2020-01-01" if long else Fixed("2025-06-01"), sale_price=max(result, 0), cost=max(-result, 0))


def _house_loss(regime, asked, salary, loan_interest):
    r = itr2(regime, salaries=[dict(gross_salary=salary)], house_properties=[dict(kind="let_out", annual_rent=100, municipal_taxes_paid=100, loan_interest=loan_interest)])
    return r["house_property_loss_set_off"] if asked == "set_off" else r["losses_carried_forward"]["house_property"]


def _share_losses(asked, short_term, long_term, filed_on):
    r = itr2("new", filing_date=filed_on, sales=[_share(short_term, False), _share(long_term, True)], **interest(2000000))
    return r["losses_carried_forward"][asked]


def _across(regime, loss_from, income_from):
    sales, sources, facts = [], {}, {}
    if loss_from == "house":
        facts["house_properties"] = [dict(kind="let_out", annual_rent=100, municipal_taxes_paid=100, loan_interest=LOSS)]
    elif loss_from == "other_sources":
        sources |= dict(machinery_rent=1, machinery_rent_expenses=LOSS + 1)
    elif loss_from == "race_horses":
        sources["race_horse_expenses"] = LOSS
    else:
        sales.append(_share(-LOSS, loss_from == "long_term_shares"))
    if income_from == "salary":
        facts["salaries"] = [dict(gross_salary=INCOME)]
    elif income_from == "lottery":
        sources["flat_rate_income"] = [dict(kind="lottery", amount=INCOME)]
    elif income_from == "crypto":
        facts["crypto_sales"] = [dict(sale_price=INCOME)]
    else:
        sales.append(sale("other_asset", INCOME, bought_on="2015-05-01" if income_from == "long_term_gold" else Fixed("2025-05-01")))
    return sum(itr2(regime, sales=sales, other_sources=sources, **facts)["losses_set_off"].values()) > 0


def _earlier(loss_from, assessment_year, that_return_on_time, loss, income_from, income):
    facts = dict(losses_brought_forward=[{"assessment_year": assessment_year, "return_filed_on_time": that_return_on_time, loss_from: loss}])
    if income_from == "salary":
        facts["salaries"] = [dict(gross_salary=income)]
    elif income_from == "house":
        facts["house_properties"] = [dict(kind="self_occupied", arrears_of_rent_received=income)]
    elif income_from == "race_horses":
        facts["other_sources"] = dict(race_horse_receipts=income)
    else:
        facts["sales"] = [_share(income, income_from == "long_term_shares")]
    return sum(itr2("old", **facts)["losses_set_off"].values())


LOSSES = [
    Rule("house_loss", "Both", "Loss from a house set against salary", f"{RESIDENT} The person has a salary and one rented-out house whose net annual value is nil, so the interest on its loan is a loss. The return is filed on time. How much of the loss is set off against salary this year, or carried forward?",
         REGIME | {"asked": "set_off or carried_forward", "salary": "gross salary, over Rs 5,00,000", "loan_interest": "interest for the year, which is the loss"}, "the amount asked for, in rupees", _house_loss, S),
    Rule("share_losses", "ITR-2", "Losses on shares carried forward", f"{ORDINARY} The person sold listed shares, with securities transaction tax paid, and has no other capital gains. Other income is interest. How much loss is carried forward to the next year?",
         {"asked": "short_term or long_term: which loss carried forward is asked for", "short_term": "net short-term result of the year, negative for a loss", "long_term": "net long-term result of the year, negative for a loss", "filed_on": "date of the first return, YYYY-MM-DD, in 2026"},
         "loss carried forward in rupees, as a positive number", _share_losses, S),
    Rule("losses_across", "ITR-2", "Which income a loss can be set against", f"{RESIDENT} The person has one loss of this year of Rs {LOSS:,} and one income of this year of Rs {INCOME:,}, and nothing else. Can the loss be set off against the income in this year? Give about 24 cases: every loss with every income in the old regime, and those that differ in the new.",
         REGIME | {"loss_from": "house (interest on a rented-out house), short_term_shares, long_term_shares, other_sources (letting out machinery) or race_horses (owning and maintaining them)",
                   "income_from": "salary, short_term_gold (short-term gain on gold), long_term_gold, lottery or crypto (gain on its sale)"}, "true or false", _across, S),
    Rule("earlier_losses", "ITR-2", "Losses of earlier years", f"{OLD} A loss computed for one earlier year is still unused. This year there is only the income named. How much of the loss is set off this year?",
         {"loss_from": "house_property (of a rented-out house), short_term, long_term (both on listed shares) or race_horses", "assessment_year": "assessment year of the loss, such as 2019-20, from 2018-19 to 2025-26",
          "that_return_on_time": "true if the return of that year was filed by its due date", "loss": "unused loss in rupees", "income_from": "salary, house, short_term_shares, long_term_shares or race_horses",
          "income": "gross salary; arrears of rent received, before any deduction; the gain on shares; or the profit of the race horses"}, "loss set off this year, in rupees", _earlier, S),
]
