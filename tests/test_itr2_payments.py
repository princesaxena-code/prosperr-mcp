"""ITR-2 instalment interest, TDS and disclosures: scenarios 40, 41 and 43. Figures are worked out by hand from the Act."""
import pytest
from pydantic import ValidationError

from tests.helpers import new2, tp2


# 40. Instalment interest (s.234C and its provisos)

def interest_on(gain_date, paid=(), **kw):
    """Salary 20.75 lakh with its tax deducted, and a short-term gain of 5 lakh: tax 1,00,000 and cess, 1,04,000."""
    sales = [dict(kind="listed_equity", bought_on="2025-04-10", sold_on=gain_date, sale_price=500000, cost=0)]
    return new2(tp2(2075000, tds_tcs=208000, sales=sales, advance_tax=[dict(paid_on=d, amount=a) for d, a in paid], **kw))["interest_234C"]


PAID = [("2026-03-31", 104000)]  # all the tax on the gain, by the last day


def test_gain_counts_only_from_the_next_instalment():
    # 15%, 45%, 75% and 100% of 1,04,000, rounded down to hundreds, at 1% for 3, 3, 3 and 1 months.
    assert interest_on("2025-06-15", PAID) == 156 * 3 + 468 * 3 + 780 * 3 + 1040
    assert interest_on("2025-06-16", PAID) == 468 * 3 + 780 * 3 + 1040
    assert interest_on("2025-09-16", PAID) == 780 * 3 + 1040
    assert interest_on("2026-01-01", PAID) == 1040


def test_gain_whose_tax_is_not_paid_counts_from_the_next_instalment_too():
    """The utility gives the relief whether or not the tax was paid. s.234C(1), first proviso, needs it to be paid: see the warnings."""
    assert interest_on("2026-03-20", PAID) == 0
    assert interest_on("2026-03-20") == interest_on("2026-01-01") == 1040
    assert interest_on("2025-06-16") == 468 * 3 + 780 * 3 + 1040
    assert interest_on("2026-01-01", [("2026-03-10", 103000)]) == 10


def test_gain_with_only_the_tax_on_other_income_paid():
    # Interest of 24 lakh, its tax of 3,12,000 paid in time, and a gain of 10 lakh in December whose tax of 2,08,000 was not paid.
    paid = [dict(paid_on=d, amount=a) for d, a in (("2025-06-10", 46800), ("2025-09-10", 93600), ("2025-12-10", 93600), ("2026-03-10", 78000))]
    sales = [dict(kind="listed_equity", bought_on="2025-04-10", sold_on="2025-12-20", sale_price=1000000, cost=0)]
    r = new2(tp2(0, salaries=[], other_sources=dict(other=2400000), sales=sales, advance_tax=paid))
    assert r["interest_234C"] == 2080
    # By the Act: 312 x 3 + 936 x 3 + 1,560 x 3 + 2,080 = 10,504 for 234C, and 2,080 x 4 for 234B in both.
    assert any("Rs 10400 is as" in w and "it could be Rs 18824" in w for w in r["warnings"])


def test_september_instalment_is_taken_until_the_20th():
    """The utility counts payments until 20 September 2025. By the Act the last day is the 15th: 468 x 3 more."""
    paid = [("2025-06-10", 15600), ("2025-12-10", 31200), ("2026-03-10", 26000)]
    assert interest_on("2025-04-20", [*paid, ("2025-09-20", 31200)]) == 0
    assert interest_on("2025-04-20", [*paid, ("2025-09-21", 31200)]) == 312 * 3


def test_late_return_with_tax_paid_after_the_due_date():
    # Tax of 2,08,000 and nothing paid until 15 August. 234C 10,504, 234B 2,080 x 5, 234A 2,080 and the fee of 5,000 come off the payment first.
    r = new2(tp2(2075000, filing_date="2026-12-28", self_assessment_tax=[dict(paid_on="2026-08-15", amount=235984)]))
    assert (r["interest_234A"], r["interest_234B"], r["interest_234C"], r["tax_payable"]) == (2080, 10400, 10504, 0)
    # By s.234A(1) only advance tax and TDS come off: 2,080 x 5 for August to December.
    assert any("it could be Rs 31304" in w and "s.234A" in w for w in r["warnings"])


def test_tax_paid_before_the_gain_arose_counts_too():
    # 60,000 in June and 44,000 in March, for a gain in January: nothing was due before it.
    assert interest_on("2026-01-01", [("2025-06-10", 60000), ("2026-03-10", 44000)]) == 0


def test_paid_in_the_next_instalment():
    assert interest_on("2025-10-01", [("2025-12-15", 78000), ("2026-03-15", 26000)]) == 0


def test_winnings_and_dividend_with_dates():
    def interest(**o):
        return new2(tp2(2075000, tds_tcs=208000, other_sources=o, advance_tax=[dict(paid_on="2026-03-31", amount=135200)]))["interest_234C"]
    lottery = dict(kind="lottery", amount=100000)  # tax 31,200
    assert interest(flat_rate_income=[dict(lottery, received_on="2026-02-01")]) == 312
    assert interest(flat_rate_income=[lottery]) == 46 * 3 + 140 * 3 + 234 * 3 + 312
    assert interest(dividend=500000, dividend_by_period=[0, 0, 0, 500000, 0]) == 1352  # tax 1,00,000 + 30,000 and cess


def test_loss_in_a_later_period_does_not_raise_earlier_tax():
    sales = [dict(kind="listed_equity", bought_on="2025-04-10", sold_on="2025-05-01", sale_price=500000, cost=0),
             dict(kind="listed_equity", bought_on="2025-04-10", sold_on="2026-02-01", sale_price=0, cost=500000)]
    r = new2(tp2(2075000, tds_tcs=208000, sales=sales))
    assert (r["net_tax"], r["interest_234C"]) == (208000, 0)


# 41. TDS (s.199, Rule 37BA)

def test_tds_of_other_years_and_people():
    details = dict(deducted_this_year=100000, brought_forward=20000, from_others=5000, carried_forward=30000, given_to_others=10000)
    assert new2(tp2(2075000, tds_details=details))["tds_tcs"] == 85000
    with pytest.raises(ValidationError, match="does not agree"):
        tp2(2075000, tds_tcs=100000, tds_details=details)
    with pytest.raises(ValidationError, match="more TDS"):
        tp2(2075000, tds_details=dict(carried_forward=1))


# 43. Disclosures (VR 456, Schedules AL and FA)

def test_schedules_to_fill():
    def named(gross, word, **kw):
        return any(word in s for s in new2(tp2(gross, **kw))["schedules_to_fill"])
    assert named(10076000, "Schedule AL") and not named(10075000, "Schedule AL")
    abroad = dict(disclosures=dict(has_foreign_assets=True))
    assert named(1000000, "Schedule FA", **abroad)
    assert not named(1000000, "Schedule FA", residence="not_ordinarily_resident", **abroad)
    assert named(1000000, "DIN", disclosures=dict(director_in_company=True))
    assert named(1000000, "unlisted shares", disclosures=dict(held_unlisted_shares=True))


def test_foreign_assets_make_a_return_compulsory():
    t = dict(filing_date="2026-09-01", disclosures=dict(has_foreign_assets=True))
    assert new2(tp2(100000, **t))["fee_234F"] == 1000
    assert new2(tp2(100000, residence="not_ordinarily_resident", **t))["fee_234F"] == 0
