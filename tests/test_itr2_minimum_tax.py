"""ITR-2 royalties, minimum tax and its credit, and start-up shares: scenarios 32 and 39. Figures are worked out by hand."""
from tests.helpers import new2, old2, tp2


def royalty(gross, amount=500000, **kw):
    return tp2(gross, other_sources=dict(other=amount), **kw)


def test_royalty_deduction_up_to_three_lakh():
    r = old2(royalty(1000000, deductions=dict(section_80qqb=500000, section_80rrb=100000)))
    assert (r["deductions_chapter_via"]["80QQB"], r["deductions_chapter_via"]["80RRB"], r["total_income"]) == (300000, 100000, 1050000)
    assert new2(royalty(1000000, deductions=dict(section_80qqb=500000)))["deductions_chapter_via"]["total_allowed"] == 0


def test_a_goa_couple_gets_the_royalty_deduction_on_its_own_half():
    """s.5A taxes half of the royalty, and s.80QQB(1) allows only royalty in the taxpayer's own income. Salary 14,50,000 is left either way."""
    def couple(amount, claimed, **kw):
        return old2(royalty(1500000, amount, spouse_income_5a={}, deductions=dict(section_80qqb=claimed, claim_royalties_despite_minimum_tax=True) | kw))
    r = couple(300000, 300000)
    assert (r["deductions_chapter_via"]["80QQB"], r["total_income"], r["net_tax"]) == (150000, 1450000, 257400)
    assert couple(800000, 800000)["deductions_chapter_via"]["80QQB"] == 300000  # the half is 4 lakh, and the limit is each person's own
    assert couple(200000, 300000)["deductions_chapter_via"]["total_allowed"] == 100000  # no more than half of the royalty entered as income
    assert couple(300000, 0, section_80rrb=300000)["deductions_chapter_via"]["80RRB"] == 150000


def test_royalty_deduction_needs_the_income_a_resident_and_a_return_on_time():
    r = old2(royalty(1000000, 200000, deductions=dict(section_80qqb=300000)))
    assert r["deductions_chapter_via"]["total_allowed"] == 200000 and "limited to the royalty" in r["warnings"][0]
    assert old2(royalty(1000000, residence="non_resident", deductions=dict(section_80qqb=300000)))["deductions_chapter_via"]["total_allowed"] == 0
    t = royalty(1000000, deductions=dict(section_80qqb=300000))
    late = old2(t.model_copy(update={"filing_date": t.filing_date.replace(month=9)}))
    assert late["deductions_chapter_via"]["total_allowed"] == 0 and any("80AC" in w for w in late["warnings"])


def mostly_shares(**kw):
    """Old regime: Rs 30 lakh of long-term gain at 12.5% makes normal tax low enough for minimum tax."""
    return royalty(350000, 300000, **{
        "deductions": dict(section_80qqb=300000, claim_royalties_despite_minimum_tax=True),
        "sales": [dict(kind="unlisted_shares", term="long", sale_price=3000000, cost=0)], **kw})


def test_minimum_tax():
    r = old2(mostly_shares())
    # Salary 3 lakh + royalty 3 lakh - 3 lakh. Normal tax 2,500 + 3,75,000 = 3,77,500, with cess 3,92,600.
    assert (r["total_income"], r["tax_with_cess"]) == (3300000, 392600)
    # Adjusted income 36 lakh at 18.5% = 6,66,000, with cess 6,92,640.
    assert r["minimum_tax"] == {"deductions_added_back": 300000, "adjusted_total_income": 3600000, "tax": 692640}
    assert (r["net_tax"], r["minimum_tax_credit_earned"]) == (692640, 300040)


def test_royalty_claim_is_left_out_if_minimum_tax_makes_it_cost_more():
    # s.115JEE(1): the chapter is only for someone who claims. Without the claim: 3,75,000 + 32,500 on 6 lakh, with cess 4,23,800.
    r = old2(mostly_shares(deductions=dict(section_80qqb=300000)))
    assert (r["total_income"], r["net_tax"], r["minimum_tax"]["tax"], r["minimum_tax_credit_earned"]) == (3600000, 423800, 0, 0)
    choice = next(w for w in r["warnings"] if "minimum tax" in w)
    assert all(figure in choice for figure in ("692640", "300040", "423800")) and "left out" in choice
    assert any("claimed, as asked" in w for w in old2(mostly_shares())["warnings"])


def test_earlier_credit_stops_at_minimum_tax_with_or_without_a_royalty_claim():
    # Total income 37 lakh: tax 9,22,500 and cess, 9,59,400. Minimum tax on 40 lakh is 7,69,600, so only 1,89,800 of the credit can
    # be used. Without the claim tax is 10,53,000 and 2,83,400 can be used (s.115JEE(3)). The tax is the same, so claiming keeps more credit.
    t = dict(gross=3750000, amount=300000, minimum_tax_credits=credits(y2425=900000))
    kept = old2(royalty(**t, deductions=dict(section_80qqb=300000, claim_royalties_despite_minimum_tax=True)))
    assert (kept["minimum_tax_credit_used"], kept["net_tax"]) == (189800, 769600)
    claimed = old2(royalty(**t, deductions=dict(section_80qqb=300000)))
    assert (claimed["minimum_tax_credit_used"], claimed["net_tax"]) == (189800, 769600)
    never = old2(royalty(**t))
    assert (never["minimum_tax_credit_used"], never["net_tax"]) == (283400, 769600)


def test_no_minimum_tax_up_to_twenty_lakh_without_the_deduction_or_in_the_new_regime():
    assert old2(mostly_shares(sales=[dict(kind="unlisted_shares", term="long", sale_price=1400000, cost=0)]))["minimum_tax"]["tax"] == 0
    assert old2(mostly_shares(deductions={}))["minimum_tax"]["tax"] == 0
    assert new2(mostly_shares())["minimum_tax"]["tax"] == 0


def test_surcharge_and_relief_on_minimum_tax():
    # Adjusted income 50.1 lakh: 9,26,850 + 10% is more than 9,25,000 + 10,000.
    r = old2(mostly_shares(sales=[dict(kind="unlisted_shares", term="long", sale_price=4410000, cost=0)]))
    assert r["minimum_tax"]["adjusted_total_income"] == 5010000 and r["minimum_tax"]["tax"] == 935000 + 37400


def credits(**years):
    return [dict(assessment_year=f"20{y[1:3]}-{y[3:]}", amount=amount) for y, amount in years.items()]


def test_credit_used_oldest_first_up_to_the_excess():
    # Total income 30 lakh: tax 7,12,500 and minimum tax 5,55,000. The excess is 1,57,500, with cess 1,63,800.
    t = tp2(3050000, minimum_tax_credits=credits(y2526=150000, y1213=60000))
    r = old2(t)
    assert (r["minimum_tax_credit_used"], r["net_tax"]) == (163800, 577200)
    assert r["minimum_tax_credits_left"] == {"2025-26": 46200}
    r = new2(t)
    assert r["minimum_tax_credit_used"] == 0 and any("115JD(7)" in w for w in r["warnings"])


def test_credit_is_kept_when_there_is_no_income():
    r = old2(tp2(0, minimum_tax_credits=credits(y2425=5000)))
    assert (r["net_tax"], r["minimum_tax_credit_used"], r["minimum_tax_credits_left"]) == (0, 0, {"2024-25": 5000})


def test_credit_stops_at_minimum_tax():
    t = royalty(4050000, 300000, deductions=dict(section_80qqb=300000, claim_royalties_despite_minimum_tax=True), minimum_tax_credits=credits(y2425=900000))
    r = old2(t)  # normal tax 10,12,500 + cess = 10,53,000; minimum tax on 43 lakh 7,95,500 + cess = 8,27,320
    assert (r["tax_with_cess"], r["minimum_tax"]["tax"], r["net_tax"]) == (1053000, 827320, 827320)
    assert r["minimum_tax_credits_left"] == {"2024-25": 900000 - 225680}


# Start-up shares (s.17(2)(vi), 191(2), 192(1C))

def test_tax_on_startup_shares_is_put_off():
    r = new2(tp2(2475000, startup_shares=dict(value_taxed_this_year=600000)))
    # Total income 24 lakh: slab tax 3,00,000; a quarter is on the shares.
    assert (r["tax_with_cess"], r["startup_share_tax_put_off"], r["net_tax"]) == (312000, 78000, 234000)


def test_put_off_tax_falls_due_later():
    r = new2(tp2(2475000, startup_shares=dict(earlier_tax_now_due=50000)))
    assert (r["startup_share_tax_now_due"], r["net_tax"]) == (50000, 362000)


def test_no_more_is_put_off_than_the_tax_there_is():
    r = new2(tp2(1285000, startup_shares=dict(value_taxed_this_year=600000)))  # 12.1 lakh: tax is only 10,000 after the rebate
    assert (r["startup_share_tax_put_off"], r["net_tax"]) == (10400, 0)
