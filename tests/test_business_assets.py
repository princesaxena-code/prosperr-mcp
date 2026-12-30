"""Assets of a business: turned into stock (s.45(2)), an industrial undertaking taken or moved (s.54D, 54G, 54GA), unsold houses of a builder (s.23(5)).
Every figure is worked out by hand from the Act."""
import pytest

from prosperr.engine import compute_itr1, compute_itr2
from prosperr.itr2.models import Itr2Taxpayer
from prosperr.models import Taxpayer
from tests.business_helpers import NEXT, PERSON, issues3, issues4, new3, old3, shop, small, warned

SHOP = [shop(1000000)]


def land(**kw):
    return {"kind": "land_or_building", "bought_on": "2024-08-01", "sold_on": "2025-12-01", "sale_price": 5000000, "cost": 2000000, **kw}


def line(sale, **kw): return new3(businesses=SHOP, sales=[sale], **kw)["capital_gains"]["sales"][0]


def new_asset(section, spent=0, on="2026-02-01", **kw):
    return [{"section": section, "spent": spent, "bought_on": on if spent else None, **kw}]


# ---- s.45(2)

def test_turned_into_stock_the_term_ends_on_that_day():
    """Held 14 months until it became stock, 28 until the stock was sold: short term. Sold as land on the last day it would be long term."""
    held = dict(bought_on="2023-08-01", sold_on="2025-12-01")
    assert line(land(**held, became_stock_on="2024-10-01"))["term"] == "short"
    assert line(land(**held))["term"] == "long"


def test_turned_into_stock_takes_the_market_value_of_that_day():
    x = line(land(bought_on="2020-08-01", became_stock_on="2024-10-01"))
    assert (x["term"], x["sale_value"], x["gain"]) == ("long", 5000000, 3000000)


def test_turned_into_stock_index_of_that_year():
    """Index 301 for 2020-21, 363 for 2024-25 and not 376 for 2025-26: 20,00,000 x 363 / 301 = 24,11,960."""
    assert line(land(bought_on="2020-08-01", became_stock_on="2024-10-01"))["indexed_cost"] == 2411960


def test_turned_into_stock_before_the_rates_changed_warns():
    old = new3(businesses=SHOP, sales=[land(bought_on="2015-08-01", became_stock_on="2024-07-22")])
    now = new3(businesses=SHOP, sales=[land(bought_on="2015-08-01", became_stock_on="2024-07-23")])
    assert warned(old, "before 23 July 2024") and not warned(now, "before 23 July 2024")


@pytest.mark.parametrize("wrong", [{"became_stock_on": "2024-07-01"}, {"became_stock_on": "2026-01-01"}, {"became_stock_on": "2025-01-01", "stamp_value": 6000000}])
def test_turned_into_stock_needs_possible_facts(wrong):
    with pytest.raises(ValueError, match="became_stock_on"):
        line(land(**wrong))


# ---- s.54D, 54G, 54GA: any gain, even short term

@pytest.mark.parametrize("section, kind", [("54D", "acquired_by_law"), ("54G", "moved_from_city"), ("54GA", "moved_to_sez")])
@pytest.mark.parametrize("spent, deposited, exempt", [(1000000, 0, 1000000), (1000000, 500000, 1500000), (4000000, 0, 3000000)])
def test_industrial_undertaking(section, kind, spent, deposited, exempt):
    x = line(land(industrial_undertaking=kind, reinvestments=new_asset(section, spent, deposited=deposited)))
    assert (x["term"], x["exemptions"], x["taxable_gain"]) == ("short", {section: exempt}, 3000000 - exempt)


@pytest.mark.parametrize("section, kind, on, allowed", [
    ("54D", "acquired_by_law", "2025-11-30", False), ("54D", "acquired_by_law", "2025-12-01", True), ("54D", "acquired_by_law", "2028-12-02", False),
    ("54G", "moved_from_city", "2024-12-01", True), ("54G", "moved_from_city", "2024-11-30", False), ("54GA", "moved_to_sez", "2028-12-01", True)])
def test_industrial_undertaking_time(section, kind, on, allowed):
    assert bool(line(land(industrial_undertaking=kind, reinvestments=new_asset(section, 1000000, on)))["exemptions"]) == allowed


def test_industrial_undertaking_must_be_the_right_one():
    r = new3(businesses=SHOP, sales=[land(industrial_undertaking="moved_from_city", reinvestments=new_asset("54D", 1000000))])
    assert r["capital_gains"]["sales"][0]["exemptions"] == {} and warned(r, "54D not allowed")


def test_industrial_machinery_with_depreciation():
    x = line({"kind": "depreciated_asset", "sold_on": "2025-12-01", "sale_price": 900000, "cost": 400000, "industrial_undertaking": "moved_from_city",
              "reinvestments": new_asset("54G", 300000)})
    assert (x["term"], x["taxable_gain"]) == ("short", 200000)


def test_industrial_undertaking_next_year():
    """s.87 of the 2025 Act."""
    x = line(land(sold_on="2026-12-01", industrial_undertaking="moved_from_city", reinvestments=new_asset("54G", 1000000, "2027-02-01")), **NEXT)
    assert x["exemptions"] == {"54G": 1000000}


# ---- s.23(5)

def unsold(**kw): return {"kind": "unsold_stock", "loan_interest": 150000, **kw}


@pytest.mark.parametrize("completed, allowed", [(None, True), ("2025-05-01", True), ("2023-04-01", True), ("2023-03-31", False), ("2020-01-01", False)])
def test_unsold_house_for_two_years(completed, allowed):
    """Completed on 1 Apr 2023: that year ends on 31 Mar 2024, and the two years on 31 Mar 2026."""
    assert ("two years of s.23(5)" not in issues3(businesses=SHOP, house_properties=[unsold(completed_on=completed)])) == allowed


@pytest.mark.parametrize("completed, allowed", [("2024-04-01", True), ("2024-03-31", False)])
def test_unsold_house_next_year(completed, allowed):
    assert ("two years of" not in issues3(businesses=SHOP, house_properties=[unsold(completed_on=completed)], **NEXT)) == allowed


def test_interest_on_an_unsold_house():
    """No annual value, so the interest is a loss: set off in the old regime, not against other heads in the new one (s.115BAC(2)(ii))."""
    kw = dict(businesses=SHOP, house_properties=[unsold()])
    assert old3(**kw)["total_income"] == 850000 and new3(**kw)["total_income"] == 1000000


def test_these_need_itr3():
    assert "use ITR-3" in " ".join(compute_itr2(Itr2Taxpayer(**PERSON, sales=[land(became_stock_on="2025-01-01")]))["issues"])
    assert "use ITR-3" in " ".join(compute_itr2(Itr2Taxpayer(**PERSON, house_properties=[unsold()]))["issues"])
    assert "use ITR-3" in " ".join(compute_itr1(Taxpayer(**PERSON, house_properties=[unsold()]))["issues"])
    assert "23(5)" in issues4(presumptive=dict(businesses=[small(1000000)]), house_properties=[unsold()])


# ---- warnings that point to another reading

def test_depreciation_against_other_income_is_doubtful_next_year():
    """s.33(11) of the 2025 Act: still set off, with a warning. s.32(2) of the 1961 Act: settled."""
    b = [shop(100000, asset_blocks=[{"kind": "plant", "rate_percent": 15, "opening_value": 4000000}])]
    kw = dict(businesses=b, other_sources={"deposit_interest": 2000000})
    this, following = new3(**kw), new3(**kw, **NEXT)
    assert this["total_income"] == following["total_income"] == 1500000
    assert warned(following, "33(11)") and not warned(this, "33(11)")


def test_export_unit_begun_in_the_extra_year_warns():
    unit = dict(profit=1000000, export_turnover=8000000, total_turnover=10000000)
    late, early = (old3(businesses=[shop(3000000)], sez_units=[{**unit, "began_on": d}]) for d in ("2020-04-01", "2020-03-31"))
    assert warned(late, "letter of approval") and not warned(early, "letter of approval")


def test_books_with_a_high_profit_point_to_44ad():
    b = [shop(2000000, turnover=15000000, cash_over_5_percent=True)]
    assert warned(new3(businesses=b), "s.44AD")
    assert not warned(new3(businesses=[shop(500000, turnover=15000000, cash_over_5_percent=True)]), "is not below what")
