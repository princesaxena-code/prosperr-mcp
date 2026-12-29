"""Attempts to break the rules for income of 2026-27: a rupee or a day either side of each limit, wrong years and odd mixes. Expected figures are by hand."""
from concurrent.futures import ThreadPoolExecutor

import pytest
from pydantic import ValidationError

from prosperr.engine import compute_itr1, compute_itr2, compute_revised_return, compute_updated_return
from prosperr.models import RevisedReturn, UpdatedReturn
from tests.helpers import tp, tp2

NEXT = dict(income_year="2026-27", filing_date="2027-07-20")
SHARE = dict(kind="listed_equity", bought_on="2020-01-01", sold_on="2026-09-01", sale_price=1125000, cost=1000000)
NEW_SHARE = SHARE | dict(bought_on="2026-04-02")


def one(gross=0, **kw): return compute_itr1(tp(gross, **NEXT | kw))
def two(gross=0, **kw): return compute_itr2(tp2(gross, **NEXT | kw))
def interest(amount, **kw): return one(salaries=[], other_sources=dict(deposit_interest=amount), **kw)
def extra_tax(**kw): return two(2475000, **kw)["new_regime"]["net_tax"] - two(2475000)["new_regime"]["net_tax"]


@pytest.mark.parametrize("regime, income, tax", [
    ("new", 400000, 0), ("new", 1200000, 0), ("new", 1200004, 0), ("new", 1200010, 10), ("new", 1200100, 104), ("new", 1270580, 73403),  # relief: 70,580 and cess
    ("new", 1270590, 73412),  # relief no longer helps: 60,000 + 15% of 70,590 and cess
    ("new", 1300000, 78000), ("new", 2400000, 312000), ("new", 2400010, 312003),
    ("old", 250000, 0), ("old", 500000, 0), ("old", 500004, 0), ("old", 500010, 13002), ("old", 1000000, 117000)])
def test_income_at_a_limit(regime, income, tax):
    assert interest(income)[f"{regime}_regime"]["net_tax"] == tax


def test_surcharge_starts_with_relief():
    def tax(income): return two(salaries=[], other_sources=dict(deposit_interest=income))["new_regime"]["net_tax"]
    assert (tax(5000000), tax(5001000)) == (1123200, 1124240)  # 10,80,000 and cess, then only the 1,000 more and cess


@pytest.mark.parametrize("born, tax", [  # on interest of 7,00,000. Seniors: 50,000 off, u/s 153
    ("1967-04-02", 54600), ("1967-04-01", 41600), ("1967-03-31", 41600), ("1947-04-02", 41600), ("1947-04-01", 31200)])
def test_birthday_around_the_end_of_the_year(born, tax):
    assert interest(700000, date_of_birth=born)["old_regime"]["net_tax"] == tax


@pytest.mark.parametrize("filed, months, fee", [("2027-07-31", 0, 0), ("2027-08-01", 1, 5000), ("2027-08-31", 1, 5000), ("2027-09-01", 2, 5000), ("2027-12-31", 5, 5000)])
def test_filing_around_the_due_date(filed, months, fee):
    r = one(1575000, filing_date=filed)["new_regime"]
    assert (r["interest_234A"], r["fee_234F"]) == (1092 * months, fee)


def test_small_late_fee():
    assert interest(450000, filing_date="2027-08-01")["new_regime"]["fee_234F"] == 1000


@pytest.mark.parametrize("filed", ["2027-03-31", "2028-01-01"])
def test_filing_too_early_or_too_late(filed):
    try:
        assert not one(1575000, filing_date=filed)["eligible"]
    except ValidationError:
        pass


@pytest.mark.parametrize("wrong", [
    dict(sales=[SHARE | dict(sold_on="2026-03-31")]), dict(sales=[SHARE | dict(sold_on="2027-04-01")]), dict(sales=[SHARE | dict(bought_on="2026-09-02")]),
    dict(income_year="2027-28"), dict(income_year="AY 2026-27"), dict(salaries=[dict(gross_salary=-1)]), dict(losses_brought_forward=[dict(assessment_year="2027-28", return_filed_on_time=True, short_term=1)])])
def test_wrong_input_is_refused(wrong):
    with pytest.raises(ValidationError):
        two(**wrong)


@pytest.mark.parametrize("paid_on", ["2026-03-31", "2027-04-01"])
def test_advance_tax_of_another_year_is_refused(paid_on):
    r = two(1575000, advance_tax=[dict(paid_on=paid_on, amount=1)])
    assert not r["eligible"] and "between 1 Apr 2026 and 31 Mar 2027" in r["issues"][0]


@pytest.mark.parametrize("sale, tax", [
    (SHARE, 0), (SHARE | dict(sale_price=1126000), 130), (SHARE | dict(bought_on="2025-09-01"), 26000),  # exactly 12 months is short-term
    (SHARE | dict(bought_on="2025-09-01", sold_on="2026-09-02"), 0)])
def test_gain_on_shares_at_a_limit(sale, tax):
    assert extra_tax(sales=[sale]) == tax


def test_a_crypto_loss_helps_nothing():
    assert extra_tax(crypto_sales=[dict(sale_price=100000, cost=0), dict(sale_price=0, cost=100000)]) == 31200


@pytest.mark.parametrize("kind, tax", [("lottery", 31200), ("online_games", 31200), ("unexplained", 39000)])
def test_no_loss_or_exemption_against_winnings(kind, tax):
    income = dict(salaries=[], other_sources=dict(flat_rate_income=[dict(kind=kind, amount=100000)]))
    assert two(**income)["new_regime"]["net_tax"] == two(**income, sales=[NEW_SHARE | dict(sale_price=0)])["new_regime"]["net_tax"] == tax
    house = dict(house_properties=[dict(kind="self_occupied", loan_interest=200000)])
    assert two(**income)["old_regime"]["net_tax"] == two(**income, **house)["old_regime"]["net_tax"]


@pytest.mark.parametrize("year, on_time, tax", [("2018-19", True, 20800), ("2019-20", True, 0), ("2026-27", True, 0), ("2025-26", False, 20800)])
def test_age_of_an_earlier_loss(year, on_time, tax):
    loss = dict(assessment_year=year, return_filed_on_time=on_time, short_term=100000)
    assert extra_tax(sales=[NEW_SHARE | dict(sale_price=1100000)], losses_brought_forward=[loss]) == tax


@pytest.mark.parametrize("filed, allowed", [("2027-12-31", True), ("2028-03-31", True), ("2028-04-01", False)])
def test_last_day_to_revise(filed, allowed):
    assert compute_revised_return(tp(1575000, **NEXT), RevisedReturn(filing_date=filed, original_regime="new"))["eligible"] is allowed


@pytest.mark.parametrize("filed, percent", [("2027-12-31", None), ("2028-01-01", 25), ("2029-03-31", 25), ("2029-04-01", 50), ("2030-03-31", 50), ("2030-04-01", 60),
                                            ("2031-03-31", 60), ("2031-04-01", 70), ("2032-03-31", 70), ("2032-04-01", None)])
def test_additional_tax_by_day(filed, percent):
    r = compute_updated_return(tp(1575000, **NEXT | dict(filing_date=filed)), UpdatedReturn(filing_date=filed))
    assert r["eligible"] is bool(percent) and (not percent or r["computation"]["additional_tax_percent"] == percent)


def test_both_years_at_the_same_time():
    def total(year):
        filed = "2026-07-20" if year == "2025-26" else "2027-07-20"
        r = compute_itr1(tp(salaries=[], income_year=year, filing_date=filed, other_sources=dict(family_pension=300000, deposit_interest=1500000)))
        return year, r["new_regime"]["total_income"]
    with ThreadPoolExecutor(8) as pool:
        assert set(pool.map(total, ["2025-26", "2026-27"] * 100)) == {("2025-26", 1785000), ("2026-27", 1775000)}
