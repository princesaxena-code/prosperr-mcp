"""Deductions for units and new employees, and the minimum tax they bring, worked out by hand."""
import pytest

from tests.business_helpers import NEXT, new3, old3, shop, warned

PROFIT = {"businesses": [shop(10000000, turnover=100000001)]}  # audited: due 21 November


def unit(kind, began_on, claim=1, profit=1000000, **kw): return {"kind": kind, "profit": profit, "began_on": began_on, "claim_number": claim, "audit_report_filed": True, **kw}


@pytest.mark.parametrize("x, section, allowed", [
    (unit("power", "2015-04-01", 10), "80-IA", 1000000), (unit("power", "2010-04-01", 3), "80-IA", 0), (unit("power", "2017-04-01"), "80-IA", 0), (unit("power", "2016-04-01", 11), "80-IA", 0),
    (unit("industrial_park", "2011-03-31", 5), "80-IA", 0), (unit("sez_developer", "2016-05-01", 4), "80-IAB", 1000000),
    (unit("food_processing", "2021-05-01"), "80-IB", 1000000), (unit("food_processing", "2020-05-01"), "80-IB", 250000), (unit("food_processing", "2016-03-31"), "80-IB", 0),
    (unit("north_east", "2017-03-31"), "80-IE", 1000000), (unit("north_east", "2016-03-31"), "80-IE", 0),
    (unit("biodegradable_waste", "2021-04-01"), "80JJA", 1000000), (unit("biodegradable_waste", "2021-03-31"), "80JJA", 0),
    (unit("housing_project", "2021-06-01", completed_on="2026-05-31"), "80-IBA", 1000000), (unit("housing_project", "2020-06-01", completed_on="2025-06-02"), "80-IBA", 0),
    (unit("housing_project", "2016-06-01"), "80-IBA", 0), (unit("housing_project", "2022-03-31"), "80-IBA", 1000000), (unit("rental_housing", "2020-06-01"), "80-IBA", 1000000),
    (unit("ifsc_unit", "2018-04-01", 5), "80LA", 1000000), (unit("power", "2015-04-01") | {"audit_report_filed": False}, "80-IA", 0)])
def test_units_in_the_old_regime(x, section, allowed):
    assert old3(**PROFIT, unit_profits=[x])["deductions_chapter_via"].get(section, 0) == allowed


def test_new_regime_keeps_only_the_financial_centre_and_new_staff():
    r = new3(**PROFIT, unit_profits=[unit("ifsc_unit", "2018-04-01"), unit("power", "2015-04-01")], new_employees=[{"year_number": 1, "pay": 1000000}, {"year_number": 3, "pay": 500000}],
             new_employees_report_filed=True)
    assert {k: r["deductions_chapter_via"].get(k) for k in ("80LA", "80-IA", "80JJAA")} == {"80LA": 1000000, "80-IA": None, "80JJAA": 450000}


def test_financial_centre_units_get_twenty_years_from_april_2026():
    x = dict(unit_profits=[unit("ifsc_unit", "2010-04-01", 11)])
    assert "80LA" not in new3(**PROFIT, **x)["deductions_chapter_via"] and new3(**PROFIT, **x, **NEXT)["deductions_chapter_via"]["80LA"] == 1000000


def test_new_staff_needs_a_tax_audit():
    facts = dict(new_employees=[{"year_number": 1, "pay": 1000000}], new_employees_report_filed=True)
    assert warned(new3(businesses=[shop(1000000)], **facts), "80JJAA not allowed")


def test_nothing_in_a_late_return():
    r = old3(**PROFIT, unit_profits=[unit("power", "2015-04-01")], filing_date="2026-11-22", regime_option={"filed_on": "2026-08-01"})
    assert "80-IA" not in r["deductions_chapter_via"] and warned(r, "s.80AC")


def sez(began_on, **kw): return {"began_on": began_on, "profit": 1000000, "export_turnover": 8000000, "total_turnover": 10000000, **kw}


@pytest.mark.parametrize("x, allowed", [(sez("2021-03-31"), 400000), (sez("2021-04-01"), 0), (sez("2017-04-01"), 400000), (sez("2014-04-01", put_into_reserve=300000), 300000),
                                        (sez("2014-04-01"), 0), (sez("2011-03-31", put_into_reserve=300000), 0)])
def test_sez_unit(x, allowed):
    """8 lakh of export profit: the sixth to tenth year give half; later only what was put into the reserve."""
    assert old3(**PROFIT, sez_units=[x])["deductions_chapter_via"].get("10AA", 0) == allowed


def test_sez_unit_in_the_new_regime_opens_in_2026_27():
    assert "10AA" not in new3(**PROFIT, sez_units=[sez("2020-06-01")])["deductions_chapter_via"]
    r = new3(**PROFIT, sez_units=[sez("2020-06-01")], **NEXT)
    assert r["deductions_chapter_via"]["10AA"] == 400000 and warned(r, "check with a tax professional")


def test_minimum_tax():
    """Profit 1 crore, 90 lakh of it from a power unit. Normal tax on 10 lakh: 1,12,500 + cess = 1,17,000.
    Minimum: 18.5% of 1 crore = 18,50,000, surcharge 10%, cess: 21,16,400."""
    r = old3(**PROFIT, unit_profits=[unit("power", "2015-04-01", profit=9000000)])
    assert (r["total_income"], r["tax_with_cess"], r["net_tax"]) == (1000000, 117000, 2116400)
    assert r["minimum_tax_credit_earned"] == 1999400 and any("29C" in x for x in r["schedules_to_fill"])


def test_minimum_tax_of_a_financial_centre_unit():
    """9% of 1 crore = 9,00,000, surcharge 10%, cess: 10,29,600."""
    r = old3(**PROFIT, unit_profits=[unit("ifsc_unit", "2018-04-01", profit=10000000)], ifsc_unit_income=10000000)
    assert r["net_tax"] == 1029600


def test_minimum_tax_on_a_specified_business():
    """35AD of 80 lakh leaves 20 lakh. Added back: 80 lakh less 15% depreciation of 12 lakh. 18.5% of 88 lakh = 16,28,000 + 10% + 4% = 18,62,432."""
    block = {"kind": "plant", "rate_percent": 15, "bought": [{"cost": 8000000, "put_to_use_on": "2025-05-01", "for_specified_business": True}]}
    r = old3(businesses=[shop(10000000, kind="specified", turnover=100000001, asset_blocks=[block])])
    assert (r["total_income"], r["minimum_tax"]["adjusted_total_income"], r["net_tax"]) == (2000000, 8800000, 1862432)


def test_the_limit_of_80g_is_after_other_deductions():
    """10% of 1 crore less 90 lakh = 1,00,000, at half."""
    r = old3(**PROFIT, unit_profits=[unit("power", "2015-04-01", profit=9000000)], deductions={"donations_80g_50_with_limit": 500000})
    assert r["deductions_chapter_via"]["80G"] == 50000
