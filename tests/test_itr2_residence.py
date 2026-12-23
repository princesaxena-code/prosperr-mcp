"""ITR-2 residential status, non-residents and foreign income: scenarios 33 to 38. Figures are worked out by hand from the Act."""
import pytest

from prosperr.engine import compute_itr2, residential_status
from prosperr.itr2.residence import Stay
from tests.helpers import new2, old2, tp2

SETTLED = dict(days_in_last_4_years=1400, days_in_last_7_years=2500, non_resident_years_in_last_10=0, nationality="citizen")
ABROAD = dict(days_in_last_4_years=400, days_in_last_7_years=700, non_resident_years_in_last_10=9, nationality="citizen")
R, NOR, NR = "resident", "not_ordinarily_resident", "non_resident"


# 33. Residential status (s.6)

@pytest.mark.parametrize("facts, expected", [
    (dict(SETTLED, days_this_year=182), R), (dict(SETTLED, days_this_year=60), R), (dict(SETTLED, days_this_year=59), NR),
    (dict(SETTLED, days_this_year=60, days_in_last_4_years=364), NR), (dict(SETTLED, days_this_year=60, days_in_last_4_years=365), R),
    # left for a job abroad: 182 days needed
    (dict(SETTLED, days_this_year=181, left_for_work_abroad=True), NR), (dict(SETTLED, days_this_year=182, left_for_work_abroad=True), R),
    # visits: 182 days, or 120 with income here above Rs 15 lakh, and then never ordinarily resident
    (dict(SETTLED, days_this_year=181, lives_abroad_and_visited=True, income_except_foreign=1500000), NR),
    (dict(SETTLED, days_this_year=120, lives_abroad_and_visited=True, income_except_foreign=1500001), NOR),
    (dict(SETTLED, days_this_year=119, lives_abroad_and_visited=True, income_except_foreign=1500001), NR),
    (dict(SETTLED, days_this_year=182, lives_abroad_and_visited=True, income_except_foreign=1500001), R),
    (dict(SETTLED, days_this_year=60, lives_abroad_and_visited=True, nationality="other"), R),
    (dict(SETTLED, days_this_year=60, lives_abroad_and_visited=True, nationality="indian_origin"), NR),
    # not ordinarily resident
    (dict(ABROAD, days_this_year=200), NOR), (dict(SETTLED, days_this_year=200, non_resident_years_in_last_10=9), NOR),
    (dict(SETTLED, days_this_year=200, non_resident_years_in_last_10=8), R),
    (dict(ABROAD, days_this_year=200, days_in_last_7_years=729, non_resident_years_in_last_10=0), NOR),
    (dict(ABROAD, days_this_year=200, days_in_last_7_years=730, non_resident_years_in_last_10=0), R),
    # deemed resident (s.6(1A))
    (dict(ABROAD, days_this_year=0, income_except_foreign=1500001, taxed_in_another_country=False), NOR),
    (dict(ABROAD, days_this_year=0, income_except_foreign=1500000, taxed_in_another_country=False), NR),
    (dict(ABROAD, days_this_year=0, income_except_foreign=1500001, taxed_in_another_country=False, nationality="indian_origin"), NR),
    # families
    (dict(SETTLED, days_this_year=0, status="huf"), R), (dict(SETTLED, days_this_year=0, status="huf", managed_wholly_abroad=True), NR),
    (dict(ABROAD, days_this_year=0, status="huf"), NOR)])
def test_residential_status(facts, expected):
    assert residential_status(Stay(**facts))["residence"] == expected


# 34. What a non-resident cannot claim (s.80DD, 80DDB, 80TTB, 80U, 87A and slabs)

def test_non_resident_has_no_rebate_senior_slab_or_80ttb():
    t = dict(residence=NR, date_of_birth="1950-01-01", other_sources=dict(deposit_interest=100000, savings_interest=20000))
    r = old2(tp2(350000, deductions=dict(section_80u="severe"), **t))
    assert (r["deductions_chapter_via"]["total_allowed"], r["total_income"], r["rebate_87A"]) == (10000, 410000, 0)  # 80TTA only
    assert r["tax_after_rebate"] == 8000  # exemption of Rs 2.5 lakh, not 3
    r = new2(tp2(1275000, residence=NR))
    assert (r["rebate_87A"], r["net_tax"]) == (0, 62400)


def test_not_ordinarily_resident_keeps_the_rebate():
    assert new2(tp2(1275000, residence=NOR))["net_tax"] == 0


def test_non_resident_cannot_set_unused_exemption_against_gains():
    sales = [dict(kind="listed_equity", term="short", sale_price=300000, cost=0)]
    assert new2(tp2(0, salaries=[], residence=NR, sales=sales))["tax_after_rebate"] == 60000
    assert new2(tp2(0, salaries=[], residence=NOR, sales=sales))["tax_after_rebate"] == 0


# 35. Special rates of non-residents

def test_worked_case_of_a_non_resident():
    t = tp2(0, salaries=[], residence=NR, other_sources=dict(dividend=1000000, deposit_interest=600000), sales=[
        dict(kind="unlisted_shares", term="long", sale_price=2000000, cost=1000000)])
    assert new2(t)["net_tax"] == 348400 and old2(t)["net_tax"] == 371800


def test_no_deduction_against_income_at_special_rates():
    r = old2(tp2(0, salaries=[], residence=NR, deductions=dict(section_80c=150000),
                 other_sources=dict(dividend=500000, interest_paid_to_earn_dividend=50000, deposit_interest=100000)))
    assert (r["total_income"], r["tax_after_rebate"]) == (500000, 100000)


def test_non_resident_rates():
    kinds = {"interest_foreign_currency": 20000, "interest_194LC": 5000, "interest_194LC_4": 4000, "interest_194LC_9": 9000,
             "royalty_or_technical_fees": 20000, "interest_115AC": 10000, "sportsperson_or_entertainer": 20000,
             "nri_investment_income": 20000, "dividend_ifsc": 10000}
    r = new2(tp2(0, salaries=[], residence=NR, other_sources=dict(flat_rate_income=[dict(kind=k, amount=100000) for k in kinds])))
    assert {k: v["tax"] for k, v in r["tax_at_special_rates"].items()} == kinds


RATES = dict(average_rate_at_purchase=60, average_rate_at_sale=85, buying_rate_at_sale=84.5)


@pytest.mark.parametrize("kind, bought, section, used", [
    ("listed_security", "2015-01-01", None, True), ("unlisted_shares", "2025-01-01", None, True), ("listed_equity", "2025-01-01", None, True),
    ("listed_equity", "2020-01-01", None, False),  # s.48 third proviso
    ("unlisted_shares", "2015-01-01", None, False),  # s.112(1)(c)(iii)
    ("unlisted_shares", "2015-01-01", "115E", True),  # s.115D(2) shuts out only the second proviso
    ("listed_security", "2015-01-01", "115AC", False), ("listed_security", "2015-01-01", "115AD", False), ("other_asset", "2015-01-01", None, False)])
def test_gain_in_the_currency_of_purchase(kind, bought, section, used):
    """s.48 first proviso: 17,00,000 / 85 less 6,00,000 / 60 is 10,000 units, at Rs 84.50 each. In rupees the gain is 11,00,000."""
    s = dict(kind=kind, bought_on=bought, sold_on="2025-08-01", sale_price=1700000, cost=600000, special_section=section, foreign_currency=RATES)
    r = new2(tp2(0, salaries=[], residence=NR, sales=[s]))
    assert list(r["capital_gains"]["by_rate"].values()) == [845000 if used else 1100000]
    assert any("Exchange rates not used" in w for w in r["warnings"]) != used


# Income or a sale that does not fit the residence: one of the two is wrong, so there is no result

@pytest.mark.parametrize("residence, entries, text", [
    (R, dict(other_sources=dict(flat_rate_income=[dict(kind="royalty_or_technical_fees", amount=5000000)])), "royalty_or_technical_fees: only for non-residents"),
    (NOR, dict(other_sources=dict(flat_rate_income=[dict(kind="fpi_income", amount=5000000)])), "fpi_income: only for non-residents"),
    (NR, dict(other_sources=dict(flat_rate_income=[dict(kind="patent", amount=5000000)])), "patent: only for residents"),
    (R, dict(sales=[dict(kind="unlisted_shares", bought_on="2015-01-01", sold_on="2025-08-01", sale_price=100, cost=50, special_section="115E")]),
     "Sale 1 under section 115E: only for non-residents")])
def test_income_of_the_wrong_residence_is_refused(residence, entries, text):
    r = compute_itr2(tp2(2075000, residence=residence, **entries))
    assert not r["final"] and "new_regime" not in r and text in r["issues"][0]


# 36. Treaty rates (s.90)

def test_treaty_rate_used_only_if_lower_and_with_a_certificate():
    def tax(percent, certificate=True, residence=NR):
        r = new2(tp2(0, salaries=[], residence=residence, other_sources=dict(flat_rate_income=[dict(
            kind="dividend_115A" if residence == NR else "lottery", amount=1000000,
            treaty=dict(rate_percent=percent, has_residency_certificate=certificate))])))
        return r["tax_after_rebate"], len(r["warnings"])
    assert tax(15) == (150000, 0) and tax(25) == (200000, 0)
    assert tax(15, certificate=False) == (200000, 1) and tax(15, residence=R) == (300000, 1)


def test_treaty_and_normal_rate_on_the_same_kind_are_both_shown():
    dividends = [dict(kind="dividend_115A", amount=100000), dict(
        kind="dividend_115A", amount=200000, treaty=dict(rate_percent=10, has_residency_certificate=True))]
    r = new2(tp2(0, salaries=[], residence=NR, other_sources=dict(flat_rate_income=dividends)))
    assert {k: v["tax"] for k, v in r["tax_at_special_rates"].items()} == {"dividend_115A": 20000, "dividend_115A_treaty_10": 20000}


def test_no_surcharge_on_treaty_income():
    r = new2(tp2(0, salaries=[], residence=NR, other_sources=dict(flat_rate_income=[dict(
        kind="dividend_115A", amount=6000000, treaty=dict(rate_percent=10, has_residency_certificate=True))])))
    assert (r["surcharge"], r["net_tax"]) == (0, 624000)


# Late fee: no return is needed when tax was deducted in full on such income (s.115A(5), 115G)

@pytest.mark.parametrize("tds, other, fee", [(200000, {}, 0), (100000, {}, 5000), (200000, dict(deposit_interest=1), 5000)])
def test_late_fee_of_a_non_resident(tds, other, fee):
    r = new2(tp2(0, salaries=[], residence=NR, filing_date="2026-09-01", tds_tcs=tds, other_sources=dict(dividend=1000000, **other)))
    assert r["fee_234F"] == fee


# 37. Foreign income of residents (s.90, 91, Rule 128)

def test_relief_is_the_lower_of_the_two_taxes():
    # 24 lakh with 4 lakh from abroad: tax 3,12,000, so 13% on average.
    def relief(paid, treaty):
        r = new2(tp2(2075000, other_sources=dict(other=400000), foreign_income=[
            dict(country="X", income=400000, tax_paid=paid, treaty_country=treaty)]))
        return r["relief_90"], r["relief_91"], r["net_tax"]
    assert relief(40000, True) == (40000, 0, 272000)
    assert relief(90000, True) == (52000, 0, 260000) and relief(90000, False) == (0, 52000, 260000)


def test_relief_on_a_foreign_gain_uses_the_tax_on_that_gain():
    r = new2(tp2(2075000, sales=[dict(kind="other_asset", term="long", sale_price=400000, cost=0)], foreign_income=[
        dict(country="X", kind="long_term_112", income=400000, tax_paid=90000, treaty_country=True)]))
    assert r["relief_90"] == 52000  # 12.5% and cess


def test_sources_are_not_added_together():
    r = new2(tp2(2075000, other_sources=dict(other=400000), foreign_income=[
        dict(country="X", income=200000, tax_paid=60000, treaty_country=True), dict(country="Y", income=200000, tax_paid=2000, treaty_country=True)]))
    assert r["relief_90"] == 26000 + 2000


def test_no_relief_for_a_non_resident():
    r = new2(tp2(2475000, residence=NR, foreign_income=[dict(country="X", income=1, tax_paid=1, treaty_country=True)]))
    assert r["relief_90"] == 0 and any("not taxed in India" in w for w in r["warnings"])


# 38. Retirement accounts abroad (s.89A, Rule 21AAA)

def test_account_income_put_off_until_withdrawal():
    accounts = dict(income_accrued=300000, deferred=200000, withdrawn=50000)
    r = new2(tp2(2075000, retirement_accounts_abroad=accounts))
    assert r["other_sources"]["income_from_other_sources"] == 150000 and any("10-EE" in s for s in r["schedules_to_fill"])
    assert new2(tp2(2075000, residence=NOR, retirement_accounts_abroad=accounts))["total_income"] == 2000000


# Ordinary interest of a non-resident under a treaty: the treaty's rate or slab rates, whichever costs less (s.90(2))

def nro_interest(*amounts, percent=15, certificate=True, residence=NR, regime=new2, **more):
    treaty = dict(rate_percent=percent, has_residency_certificate=certificate)
    return regime(tp2(0, salaries=[], residence=residence, other_sources=dict(
        treaty_income=[dict(kind="interest", amount=a, treaty=treaty) for a in amounts], **more)))


def test_large_interest_uses_the_treaty_rate():
    r = nro_interest(3000000)  # slab tax would be 4,80,000
    assert r["tax_at_special_rates"]["interest_treaty_15"]["tax"] == 450000
    assert (r["total_income"], r["net_tax"]) == (3000000, 468000)


def test_small_interest_stays_at_slab_rates():
    assert nro_interest(400000)["net_tax"] == 0  # 15% would be 60,000
    r = nro_interest(1000000)  # slabs: 20,000 + 20,000 = 40,000. No rebate for a non-resident
    assert (r["tax_at_special_rates"], r["net_tax"]) == ({}, 41600)
    assert nro_interest(1000000, regime=old2)["net_tax"] == 117000  # slabs: 1,12,500


def test_each_income_is_decided_on_its_own():
    r = nro_interest(400000, 3000000)
    assert r["other_sources"]["income_from_other_sources"] == 400000 and r["net_tax"] == 468000


def test_treaty_rate_on_interest_needs_a_certificate_and_a_non_resident():
    r = nro_interest(3000000, certificate=False)
    assert r["net_tax"] == 499200 and "residency certificate" in " ".join(r["warnings"])
    assert nro_interest(3000000, residence=R)["net_tax"] == 499200


def test_treaty_interest_with_other_income():
    r = nro_interest(1000000, deposit_interest=2400000)  # 3,00,000 on 24 lakh, and 15% of 10 lakh
    assert r["net_tax"] == (300000 + 150000) * 104 // 100
