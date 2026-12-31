"""ITR-3: business profit, depreciation, losses, audit and due dates, worked out by hand from the Act."""
import pytest

from prosperr.engine import compute_itr3
from tests.business_helpers import NEXT, issues3, new3, old3, shop, small, t3, warned


def one(profit=1000000, name="new", year=None, **kw):
    r = (new3 if name == "new" else old3)(businesses=[shop(profit, **kw)], **(year or {}))
    return r["business"]["businesses"][0]


def block(rate=15, kind="plant", **kw): return {"kind": kind, "rate_percent": rate, **kw}
def bought(cost, day="2025-06-01", **kw): return {"cost": cost, "put_to_use_on": day, **kw}


# ---- the profit in the books and what the Act changes

def test_disallowances():
    """30% of 1,00,000 without TDS; NPS above 14% of 5,00,000; the rest in full."""
    lines = one(not_allowed={"personal": 10000, "income_tax": 20000, "tds_not_paid_residents": 100000, "tds_not_paid_non_residents": 5000, "cash_payments": 15000,
                             "employer_nps": 80000, "employer_nps_salaries": 500000})
    assert lines["not_allowed"] == {"personal": 10000, "income_tax": 20000, "tds_not_paid_non_residents": 5000, "cash_payments": 15000,
                                    "tds_not_paid_residents": 30000, "employer_nps": 10000}
    assert lines["profit"] == 1090000


def test_income_of_other_heads_in_the_books():
    lines = one(taxed_elsewhere={"dividend_and_interest": 50000, "capital_gains": -20000, "exempt": 30000, "expenses_for_them": 4000})
    assert lines["profit"] == 1000000 - 50000 + 20000 - 30000 + 4000


@pytest.mark.parametrize("direct, investment, claimed, expected", [(5000, 1000000, 500000, 15000), (5000, 1000000, 12000, 12000), (0, 0, 9000, 0)])
def test_14a(direct, investment, claimed, expected):
    x = {"direct_expenses": direct, "average_investment": investment, "expenses_claimed": claimed}
    assert one(not_allowed={"to_exempt_income": x})["profit"] == 1000000 + expected


def due(kind, paid_on, limit=None): return {"kind": kind, "amount": 1000, "paid_on": paid_on, "supplier_time_limit": limit}


@pytest.mark.parametrize("x, added", [
    (due("tax_or_duty", "2026-08-31"), 0), (due("tax_or_duty", "2026-09-01"), 1000), (due("bonus", None), 1000),
    (due("micro_or_small_supplier", "2026-04-20", "2026-04-20"), 0), (due("micro_or_small_supplier", "2026-04-21", "2026-04-20"), 1000),
    (due("micro_or_small_supplier", "2026-03-31", "2025-12-31"), 0), (due("micro_or_small_supplier", "2026-07-01", "2026-02-01"), 1000)])
def test_43b(x, added):
    assert one(unpaid_dues=[x])["profit"] == 1000000 + added


def test_43b_goes_by_the_due_date_of_an_audited_business():
    """Turnover above Rs 10 crore: the return is due on 21 November, so GST paid in October counts."""
    late = [due("tax_or_duty", "2026-10-15")]
    assert one(unpaid_dues=late, turnover=100000001)["profit"] == 1000000 and one(unpaid_dues=late)["profit"] == 1001000


def test_employees_share_of_the_fund():
    """1961 Act: by the fund's own date. From April 2026: by the due date of the return."""
    assert one(employees_fund_shares=[{"amount": 5000, "due_on": "2025-10-15", "credited_on": "2025-10-16"}])["profit"] == 1005000
    after = [{"amount": 5000, "due_on": "2026-10-15", "credited_on": "2027-05-01"}, {"amount": 700, "due_on": "2026-10-15", "credited_on": None}]
    assert one(employees_fund_shares=after, year=NEXT)["profit"] == 1000700


def test_property_held_as_stock():
    """s.43CA: 110% of the price is still accepted."""
    sold = [{"price": 1000000, "stamp_value": 1100000}, {"price": 1000000, "stamp_value": 1100001}]
    assert one(added_income={"property_sold": sold, "liabilities_given_up": 7000})["profit"] == 1000000 + 100001 + 7000


def test_spread_expenses():
    """35D: a fifth of the lower of 3,00,000 and 5% of 40 lakh. 35DDA: a fifth of 5,00,000, of which all was in the books. 35E: a tenth, up to the mine's income."""
    spread = [{"kind": "preliminary", "spent": 300000, "project_cost": 4000000, "year_number": 5}, {"kind": "voluntary_retirement", "spent": 500000, "year_number": 1, "in_books": 500000},
              {"kind": "minerals", "spent": 900000, "year_number": 10, "income_from_mine": 50000}, {"kind": "preliminary", "spent": 300000, "project_cost": 4000000, "year_number": 6}]
    assert one(also_allowed={"spread": spread})["profit"] == 1000000 - 40000 + 400000 - 50000


def test_research_by_regime():
    research = {"research": [{"kind": "donation", "amount": 100000, "in_books": 100000}, {"kind": "own_research", "amount": 50000}]}
    assert one(also_allowed=research)["profit"] == 1000000 + 100000 - 50000  # s.115BAC(2)
    assert one(also_allowed=research, name="old")["profit"] == 950000


def test_tea_deposit_and_farm_share():
    """33AB: 40% of 10,00,000 at most, before Rule 8 takes 40% as business income. In the new regime there is no 33AB."""
    old, new = (one(crop="tea", also_allowed={"tea_coffee_rubber_deposit": 500000}, name=name) for name in ("old", "new"))
    assert (old["special_accounts_33AB_33ABA"], old["profit"], old["farm_income"]) == (400000, 240000, 360000)
    assert (new["profit"], new["farm_income"]) == (400000, 600000)


@pytest.mark.parametrize("crop, percent", [("rubber", 35), ("coffee_cured", 25), ("coffee_roasted", 40), ("tea", 40)])
@pytest.mark.parametrize("year", [{}, NEXT])
def test_farm_income_raises_the_rate(crop, percent, year):
    r = new3(businesses=[shop(5000000, crop=crop)], **year)
    assert r["total_income"] == 50000 * percent and r["agricultural_income_for_rate"] == 5000000 - 50000 * percent


def test_own_farm_produce():
    assert one(own_farm_produce_used=300000)["profit"] == 700000  # Rule 7


# ---- depreciation

def test_depreciation_by_block():
    """15% of 4,00,000 + 1,00,000, and 7.5% of 2,00,000 used from 3 October (180 days); 4 October is short of it."""
    b = block(opening_value=400000, bought=[bought(100000), bought(200000, "2025-10-04")])
    lines = one(asset_blocks=[b], depreciation_in_books=90000)
    assert lines["depreciation"] == 75000 + 15000 and lines["profit"] == 1000000 and lines["closing_values"] == [610000]
    assert one(asset_blocks=[block(bought=[bought(200000, "2025-10-03")])])["depreciation"] == 30000


def test_sale_comes_off_the_full_rate_part_first():
    b = block(opening_value=100000, bought=[bought(200000, "2026-01-01")], sold=[{"amount": 150000}])
    assert one(asset_blocks=[b])["depreciation"] == 11250  # 7.5% of 1,50,000


def test_asset_not_yet_used_and_paid_in_cash():
    b = block(bought=[bought(100000, None), bought(100000, paid_in_cash=30000)])
    lines = one(asset_blocks=[b])
    assert (lines["depreciation"], lines["closing_values"]) == (10500, [159500])


def test_private_use():
    assert one(asset_blocks=[block(opening_value=100000, business_use_percent=60)])["depreciation"] == 9000


def test_45_percent_only_in_the_old_regime():
    b = [block(45, opening_value=100000)]
    assert (one(asset_blocks=b)["depreciation"], one(asset_blocks=b, name="old")["depreciation"]) == (40000, 45000)


def test_additional_depreciation():
    """20% on 1,00,000; 10% on 1,00,000 used late; the other 10% of last year's 50,000. Old regime only."""
    b = [block(bought=[bought(100000, new_plant_of_manufacturer=True), bought(100000, "2026-02-01", new_plant_of_manufacturer=True)], new_plant_of_last_year=50000, opening_value=100000)]
    old, new = one(asset_blocks=b, name="old"), one(asset_blocks=b)
    assert (new["depreciation"], old["additional_depreciation"], old["depreciation"]) == (37500, 35000, 72500)


def test_gain_and_loss_on_a_block():
    """s.50: short-term, at slab rates, and no depreciation."""
    gain = new3(businesses=[shop(1000000, asset_blocks=[block(opening_value=100000, sold=[{"amount": 160000, "selling_expenses": 10000}])])])
    assert gain["capital_gains"]["by_rate"]["short_term_slab"] == 50000 and gain["total_income"] == 1050000
    loss = new3(businesses=[shop(1000000, asset_blocks=[block(opening_value=100000, sold=[{"amount": 30000}], nothing_left=True)])])
    assert loss["losses_carried_forward"]["short_term"] == 70000 and loss["total_income"] == 1000000


def test_building_sold_below_its_stamp_value():
    b = block(10, "building", opening_value=1000000, sold=[{"amount": 1200000, "stamp_value": 1500000}])
    assert new3(businesses=[shop(asset_blocks=[b])])["capital_gains"]["by_rate"]["short_term_slab"] == 500000


def test_power_assets():
    """5.28% straight line; half if used late; loss on scrap u/s 32(1)(iii); depreciation taken back u/s 41(2)."""
    assets = [{"cost": 1000000, "rate_percent": 5.28}, {"cost": 1000000, "rate_percent": 5.28, "used_for_less_than_180_days": True},
              {"cost": 100000, "rate_percent": 5.28, "depreciation_so_far": 40000, "sold_for": 25000}, {"cost": 100000, "rate_percent": 5.28, "depreciation_so_far": 40000, "sold_for": 90000}]
    assert one(power_assets=assets)["profit"] == 1000000 - 52800 - 26400 - 35000 + 30000


def test_specified_business_capital():
    """35AD: all of 10,00,000 at once in the old regime, and a loss only for such businesses; 15% depreciation in the new one."""
    facts = dict(kind="specified", asset_blocks=[block(bought=[bought(1000000, for_specified_business=True)])])
    old, new = (f(businesses=[shop(600000, **facts), shop(2000000)]) for f in (old3, new3))
    assert (old["total_income"], old["losses_carried_forward"]["specified"]) == (2000000, 400000)
    assert new["total_income"] == 2450000


# ---- losses

def test_business_loss_never_against_salary():
    r = new3(businesses=[shop(-900000)], salaries=[{"gross_salary": 1075000}], other_sources={"deposit_interest": 200000})
    assert r["total_income"] == 1000000 and r["losses_carried_forward"]["business"] == 700000


def test_speculation():
    """Intraday loss stays with speculation; an F&O loss can use intraday profit."""
    intraday = new3(businesses=[shop(-100000, kind="speculation"), shop(500000)])
    assert intraday["total_income"] == 500000 and intraday["losses_carried_forward"]["speculation"] == 100000
    fno = new3(businesses=[shop(300000, kind="speculation"), shop(-200000)])
    assert fno["total_income"] == 100000


def loss(year, **kw): return {"assessment_year": year, "return_filed_on_time": True, **kw}


def test_earlier_losses():
    """Business: eight years. Speculation: four. Not if that return was late. Depreciation needs neither, and goes after the losses."""
    facts = dict(losses_brought_forward=[loss("2018-19", business=100000), loss("2021-22", speculation=50000), loss("2022-23", speculation=40000),
                                         loss("2020-21", business=70000) | {"return_filed_on_time": False}],
                 depreciation_brought_forward=[{"assessment_year": "2005-06", "amount": 950000}], other_sources={"deposit_interest": 60000})
    r = new3(businesses=[shop(800000), shop(45000, kind="speculation")], **facts)
    used = r["losses_set_off"]
    assert (used["earlier_business_loss"], used["earlier_speculation_loss"], used["earlier_depreciation"]) == (100000, 40000, 765000)
    assert r["earlier_losses_carried_forward"] == {"depreciation": {"2005-06": 185000}} and r["total_income"] == 0


def test_parts_of_losses_the_new_regime_ends():
    facts = dict(businesses=[shop(1000000)], losses_brought_forward=[loss("2023-24", business=300000, business_from_deductions_barred_in_new_regime=100000)],
                 depreciation_brought_forward=[{"assessment_year": "2023-24", "amount": 200000, "from_deductions_barred_in_new_regime": 50000}])
    assert (new3(**facts)["total_income"], old3(**facts)["total_income"]) == (650000, 500000)


def test_loss_in_a_late_return():
    """s.80: the business loss is lost, the depreciation is not."""
    r = new3(businesses=[shop(-300000, asset_blocks=[block(opening_value=100000)])], filing_date="2026-09-01")
    assert (r["losses_carried_forward"]["business"], r["losses_carried_forward"]["depreciation"]) == (0, 15000)
    assert new3(businesses=[shop(-300000)], filing_date="2026-08-31")["losses_carried_forward"]["business"] == 300000


def test_closed_business():
    r = new3(closed_businesses=[{"received": 500000, "loss_of_last_year": 350000}])
    assert r["total_income"] == 150000


def test_presumptive_income_in_the_new_act_takes_no_loss():
    facts = dict(businesses=[shop(-500000)], presumptive={"businesses": [small(10000000)]}, other_sources={"deposit_interest": 100000})
    old_act, new_act = new3(**facts), new3(**facts, **NEXT)
    assert (old_act["total_income"], old_act["losses_carried_forward"]["business"]) == (200000, 0)
    assert (new_act["total_income"], new_act["losses_carried_forward"]["business"]) == (600000, 400000)


# ---- firms, associations, family

def test_partner():
    """Interest and pay less what the firm was not allowed and own expenses. The share of profit is exempt. The firm's audit moves the date."""
    firm = {"name": "f", "share_of_profit": 900000, "interest": 100000, "pay": 500000, "not_allowed_to_firm": 50000, "expenses": 30000, "firm_is_audited": True}
    r = new3(firms=[firm])
    assert (r["total_income"], r["due_date"], r["business"]["exempt_share_of_firms_profit"]) == (520000, "2026-11-21", 900000)
    assert new3(firms=[firm | {"firm_is_audited": False}])["due_date"] == "2026-08-31"
    assert new3(firms=[firm | {"firm_has_transfer_pricing_report": True}])["due_date"] == "2026-11-30"


def test_share_of_an_association():
    """10,00,000 from the shop and 6,00,000 share: 16,00,000, tax 1,20,000 + cess. Relief at the average rate: 6/16 of it."""
    facts = dict(businesses=[shop(1000000)])
    r = new3(**facts, association_shares=[{"name": "a", "share": 600000, "association_taxed_at": "ordinary_rates"}])
    assert (r["total_income"], r["relief_share_of_association"], r["net_tax"]) == (1600000, 46800, 78000)
    assert new3(**facts, association_shares=[{"name": "a", "share": 600000, "association_taxed_at": "highest_rate"}])["total_income"] == 1000000
    assert new3(**facts, association_shares=[{"name": "a", "share": 600000, "association_taxed_at": "not_taxed"}])["net_tax"] == 124800


def test_spouses_business_run_on_the_taxpayers_money():
    r = new3(businesses=[shop(1000000)], income_of_others=[{"whose": "spouse", "business": -200000}])
    assert r["total_income"] == 800000


def test_goa_couple():
    """s.5A: half of both spouses' business income; salary is not shared."""
    r = new3(businesses=[shop(1000000)], salaries=[{"gross_salary": 675000}], spouse_income_5a={"business": 600000})
    assert r["total_income"] == 600000 + 800000


def test_huf_has_no_rebate():
    assert new3(businesses=[shop(600000)], status="huf")["net_tax"] == 10400


# ---- non-residents

@pytest.mark.parametrize("kind, percent", [("ships", 7.5), ("cruise_ships", 20), ("aircraft", 5), ("mineral_oil", 10), ("electronics", 25)])
@pytest.mark.parametrize("year", [{}, NEXT])
def test_share_of_receipts(kind, percent, year):
    r = new3(residence="non_resident", non_resident_businesses=[{"kind": kind, "receipts": 10000000}], **year)
    assert r["total_income"] == 100000 * percent


def test_44bb_bars_earlier_business_losses_for_the_year():
    facts = dict(residence="non_resident", businesses=[shop(400000)], losses_brought_forward=[loss("2024-25", business=300000)],
                 depreciation_brought_forward=[{"assessment_year": "2024-25", "amount": 50000}])
    oil, ship = ({"non_resident_businesses": [{"kind": k, "receipts": 1000000}]} for k in ("mineral_oil", "ships"))
    r = new3(**facts, **oil)
    assert r["total_income"] == 500000 and r["earlier_losses_carried_forward"] == {"business": {"2024-25": 300000}, "depreciation": {"2024-25": 50000}}
    assert new3(**facts, **ship)["total_income"] == 125000


def test_head_office_expenses():
    """5% of 11,00,000 (income before them) is allowed out of 1,00,000. With a loss, 5% of the average of three years."""
    r = new3(residence="non_resident", businesses=[shop(1000000, head_office_expenses=100000)])
    assert r["total_income"] == 1045000
    r = new3(residence="non_resident", businesses=[shop(-500000, head_office_expenses=100000)], average_adjusted_income=400000)
    assert r["losses_carried_forward"]["business"] == 420000


# ---- audit, dates and forms

@pytest.mark.parametrize("facts, date", [
    (dict(turnover=10000000), "2026-08-31"), (dict(turnover=10000001, cash_over_5_percent=True), "2026-11-21"), (dict(turnover=100000000, cash_over_5_percent=False), "2026-08-31"),
    (dict(turnover=100000001, cash_over_5_percent=False), "2026-11-21"), (dict(kind="profession", turnover=5000001), "2026-11-21"),
    (dict(kind="profession", turnover=5000000, named_profession=True), "2026-11-21"), (dict(kind="profession", turnover=5000000), "2026-08-31"),
    (dict(kind="profession", turnover=1900000, named_profession=True), "2026-08-31")])
def test_audit_by_turnover(facts, date):
    """Profit is 10,00,000: under half of a doctor's Rs 50 lakh, but over half of Rs 19 lakh (s.44ADA(4))."""
    assert new3(businesses=[shop(1000000, **facts)])["due_date"] == date


def test_cash_share_must_be_known():
    assert "cash_over_5_percent" in issues3(businesses=[shop(turnover=10000001)])


def test_audit_after_leaving_44ad_only_above_the_exemption_limit():
    left = {"audit": {"left_44ad": True}}
    assert new3(businesses=[shop(400000)], **left)["due_date"] == "2026-08-31" and new3(businesses=[shop(400010)], **left)["due_date"] == "2026-11-21"
    assert old3(businesses=[shop(400000)], **left)["due_date"] == "2026-11-21"  # the limit there is Rs 2.5 lakh


@pytest.mark.parametrize("year", [{}, NEXT])
def test_tax_on_money_kept_abroad(year):
    """18% of 1 crore = 18,00,000; surcharge 12% = 2,16,000; cess 4% of 20,16,000 = 80,640. It stays out of the net tax."""
    r = new3(businesses=[shop(1000000, added_income={"arms_length_increase": 100000})], money_kept_abroad=10000000, **year)
    assert (r["total_income"], r["tax_on_money_kept_abroad"], r["net_tax"]) == (1100000, 2096640, 0) and warned(r, "challan of its own")


def test_80gga_for_a_partner_with_only_the_share_of_profit():
    """s.80GGA(3) bars business income. An exempt share is none (VR 654)."""
    r = old3(firms=[{"name": "f", "share_of_profit": 500000, "firm_is_audited": False}], other_sources={"deposit_interest": 900000}, deductions={"section_80gga": 50000})
    assert r["total_income"] == 850000


def test_foreign_tax_on_business_income():
    """10,00,000 of 20,00,000 was earned abroad. Tax 2,00,000 + cess = 2,08,000: half of it, 1,04,000, is the most that is given back."""
    abroad = [{"country": "USA", "income": 1000000, "tax_paid": 150000, "treaty_country": True}]
    result = compute_itr3(t3(businesses=[shop(2000000)], foreign_income=abroad))
    assert result["new_regime"]["net_tax"] == 104000 and not any(q["id"].startswith("foreign_income_missing") for q in result["questions"])


def test_low_profit_in_the_new_act_needs_an_audit():
    """s.58(3): less than 6% of turnover, and income above the limit."""
    facts = dict(other_sources={"deposit_interest": 500000}, **NEXT)
    assert new3(businesses=[shop(290000)], **facts)["audit_needed"] and not new3(businesses=[shop(300000)], **facts)["audit_needed"]
    assert not new3(businesses=[shop(290000)], other_sources={"deposit_interest": 500000})["audit_needed"]
    poor = new3(businesses=[shop(290000)], **NEXT)
    assert not poor["audit_needed"] and warned(poor, "names no income limit")


def test_late_after_21_november():
    """13,00,000: tax 75,000 + cess. Filed 22 Dec: 22 Nov to 21 Dec is a month and 22 Dec begins another."""
    facts = dict(kind="profession", turnover=6000000)
    for day, months in (("2026-11-21", 0), ("2026-11-22", 1), ("2026-12-21", 1), ("2026-12-22", 2)):
        r = new3(businesses=[shop(1300000, **facts)], filing_date=day)
        assert (r["net_tax"], r["interest_234A"], r["fee_234F"]) == (78000, 780 * months, 5000 if months else 0), day


def test_due_date_without_business_income_of_the_year():
    r = new3(depreciation_brought_forward=[{"assessment_year": "2020-21", "amount": 100000}], other_sources={"deposit_interest": 900000})
    assert (r["total_income"], r["due_date"]) == (800000, "2026-07-31")


def test_who_can_use_it():
    assert "use ITR-1 or ITR-2" in issues3(salaries=[{"gross_salary": 1000000}])
    assert "non-residents only" in issues3(non_resident_businesses=[{"kind": "ships", "receipts": 1}])
    assert "residents only" in issues3(residence="non_resident", presumptive={"businesses": [small(100000)]})


def test_forms_and_books():
    r = new3(businesses=[shop(1000000, turnover=100000001)], audit={"transfer_pricing_report": True})
    assert {"Form 3CA or 3CB with 3CD: audit report", "Form 3CEB: report on transactions with related parties"} <= set(r["schedules_to_fill"])
    assert warned(r, "Books of account must be kept") and r["due_date"] == "2026-11-30"
    assert warned(new3(businesses=[shop(1000000, turnover=100000001)], **NEXT), "Rs 75,000")


def test_royalty_of_a_profession():
    """80QQB counts royalty in the profit, and is lost only after the profession's due date."""
    facts = dict(businesses=[shop(1500000, kind="profession", turnover=2000000)], royalty_in_business_income=250000, deductions={"section_80qqb": 250000}, regime_option={"filed_on": "2026-08-01"})
    assert old3(**facts, filing_date="2026-08-31")["deductions_chapter_via"]["80QQB"] == 250000
    assert "80QQB" not in old3(**facts, filing_date="2026-09-01")["deductions_chapter_via"]
    assert old3(**facts, filing_date="2026-08-31", spouse_income_5a={})["deductions_chapter_via"]["total_allowed"] == 125000  # s.5A: half of it is the spouse's


def test_80gga_is_not_for_a_business():
    r = old3(businesses=[shop(1000000)], deductions={"section_80gga": 50000})
    assert r["total_income"] == 1000000 and warned(r, "80GGA")


def test_review_asks_about_the_business():
    asked = {q["id"].rsplit("-", 1)[0] for q in compute_itr3(t3(businesses=[shop(1000000, depreciation_in_books=100)]))["questions"]}
    assert {"regime_option", "firms", "old_depreciation", "left_44ad", "not_allowed:1", "unpaid:1", "assets:1"} <= asked
