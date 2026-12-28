"""ITR-2, scenarios 1 to 4 of docs/itr2_scenarios.md. Expected figures are worked out by hand from the Act."""
import random

import pytest

from prosperr.engine import compute_itr1, compute_itr2
from prosperr.itr2.models import Itr2Taxpayer
from tests.helpers import new2, old2, tp2
from tests.invented import itr1_taxpayer

LET_OUT = {"kind": "let_out", "annual_rent": 100000}


def tax(r):
    return [r[k] for k in ("total_income", "tax_after_rebate", "surcharge_before_relief", "marginal_relief", "cess", "net_tax")]


# 1. Everything ITR-1 handles

def test_same_result_as_itr1():
    rng, compared = random.Random(1), 0
    for _ in range(400):
        t = itr1_taxpayer(rng).model_copy(update={"ltcg_112a": 0})
        first = compute_itr1(t)
        second = compute_itr2(Itr2Taxpayer(**t.model_dump(include=set(Itr2Taxpayer.model_fields))))
        for regime in ("new_regime", "old_regime"):
            r = first.get(regime, {})
            if "net_tax" in r and not any("ITR-2" in issue for issue in r["issues"]):
                compared += 1
                two = second[regime]
                # ITR-1 shows a house loss after set-off; ITR-2 shows all of it, with the set-off on its own line. ITR-2 also
                # has more lines under other sources.
                shown = {"income_from_house_property": max(two["income_from_house_property"], -two["house_property_loss_set_off"]),
                         "other_sources": {k: two["other_sources"][k] for k in r["other_sources"]}, "warnings": r["warnings"]}
                same = r.keys() & two.keys()
                assert {k: r[k] for k in same} == {k: (two | shown)[k] for k in same}
    assert compared > 500


def test_business_income_needs_another_form():
    assert "ITR-3" in compute_itr2(tp2(1500000, has_business_income=True))["issues"][0]


# 2. Surcharge and marginal relief (FA 2026 s.2(4), (5); First Schedule Paragraph F)

def test_no_surcharge_at_exactly_50_lakh():
    assert tax(new2(tp2(5075000))) == [5000000, 1080000, 0, 0, 43200, 1123200]


def test_marginal_relief_just_above_50_lakh():
    # Tax on 51 lakh is 11,10,000. It cannot exceed 10,80,000 (tax on 50 lakh) by more than 1,00,000, so surcharge is 70,000.
    assert tax(new2(tp2(5175000))) == [5100000, 1110000, 111000, 41000, 47200, 1227200]


@pytest.mark.parametrize("income, new_rate, old_rate", [
    (8000000, 10, 10), (15000000, 15, 15), (30000000, 25, 25), (90000000, 25, 37)])
def test_surcharge_rates(income, new_rate, old_rate):
    for r, rate in (new2(tp2(income)), new_rate), (old2(tp2(income)), old_rate):
        assert (r["surcharge"], r["marginal_relief"]) == (r["tax_after_rebate"] * rate // 100, 0)


def test_dividends_never_bear_more_than_15_percent():
    # 3 crore, half of it dividend: the other half is under 2 crore, so 15% on everything.
    half = {"other_sources": {"dividend": 15000000}}
    r = new2(tp2(15075000, **half))
    assert (r["total_income"], r["surcharge"]) == (30000000, r["tax_after_rebate"] * 15 // 100)
    # 4 crore with 1 crore of dividend: a quarter of the tax at 15%, the rest at 25%.
    r = new2(tp2(30075000, other_sources={"dividend": 10000000}))
    assert (r["total_income"], r["tax_after_rebate"], r["surcharge"]) == (40000000, 11580000, 434250 + 2171250)


# 3. Houses (s.23(4), 71(3A), 71B, 115BAC(2) and (3))

def test_more_than_two_let_out_houses():
    r = new2(tp2(1000000, house_properties=[LET_OUT] * 4))
    assert r["income_from_house_property"] == 280000


def test_only_two_houses_can_be_self_occupied():
    own = {"kind": "self_occupied"}
    assert compute_itr2(tp2(1000000, house_properties=[own] * 2))["issues"] == []
    assert "Only two houses" in compute_itr2(tp2(1000000, house_properties=[own] * 3))["issues"][0]


def test_house_loss_above_2_lakh_is_carried_forward():
    t = tp2(1000000, house_properties=[{**LET_OUT, "loan_interest": 570000}])
    r = old2(t)
    assert (r["income_from_house_property"], r["house_property_loss_set_off"], r["losses_carried_forward"]["house_property"]) == (-500000, 200000, 300000)
    assert r["gross_total_income"] == 750000
    r = new2(t)
    assert (r["house_property_loss_set_off"], r["losses_carried_forward"]["house_property"], r["gross_total_income"]) == (0, 0, 925000)
    assert "cannot be set off or carried forward" in r["warnings"][0]


def test_house_loss_larger_than_other_income():
    r = old2(tp2(150000, house_properties=[{**LET_OUT, "loan_interest": 270000}]))
    assert (r["house_property_loss_set_off"], r["losses_carried_forward"]["house_property"], r["total_income"]) == (100000, 100000, 0)


# 4. Agricultural income (FA 2026 s.2(2))

def test_agricultural_income_raises_the_rate():
    # Old regime: tax on 12 lakh is 1,72,500, less tax on 2 lakh plus the 2.5 lakh exemption, 10,000.
    r = old2(tp2(1050000, agricultural_income=200000))
    assert (r["tax_at_slab_rates"], r["relief_on_agricultural_income"], r["net_tax"]) == (172500, 10000, 169000)
    # New regime: tax on 18 lakh is 1,60,000, less tax on 6 lakh, 10,000.
    r = new2(tp2(1675000, agricultural_income=200000))
    assert (r["tax_at_slab_rates"], r["relief_on_agricultural_income"], r["net_tax"]) == (160000, 10000, 156000)


@pytest.mark.parametrize("gross, agricultural", [(1675000, 5000), (475000, 900000)])
def test_agricultural_income_ignored(gross, agricultural):
    """Up to Rs 5,000, or when other income is within the exemption."""
    assert new2(tp2(gross, agricultural_income=agricultural))["net_tax"] == new2(tp2(gross))["net_tax"]


# Interest and late returns are shared with ITR-1

def test_late_dividend_is_left_out_of_earlier_instalments():
    def dividend(*periods):  # its tax of 3,43,200 is paid by 31 March
        return new2(tp2(5575000, advance_tax=[{"paid_on": "2026-03-31", "amount": 400000}], other_sources={"dividend": 1000000, "dividend_by_period": periods}))
    late, early = dividend(0, 0, 0, 0, 1000000), dividend(1000000, 0, 0, 0, 0)
    assert late["net_tax"] == early["net_tax"] and late["interest_234C"] < early["interest_234C"]


def test_old_regime_not_available_when_late():
    r = compute_itr2(tp2(6000000, filing_date="2026-09-01"))
    assert not r["old_regime"]["usable"] and r["new_regime"]["fee_234F"] == 5000


def test_rebate_grows_just_above_twelve_lakh_with_farm_income():
    """s.87A, first proviso: up to Rs 12 lakh the rebate stops at Rs 60,000. Above it, clause (b) has no such limit and leaves only
    the income above Rs 12 lakh as tax. Farm income can push the tax above Rs 60,000, so more income then costs less. The utility agrees."""
    def person(income):
        return new2(tp2(0, salaries=[], agricultural_income=500000, other_sources=dict(other=income)))
    # On 17 lakh 1,40,000, less 30,000 on 9 lakh.
    assert (person(1200000)["rebate_87A"], person(1200000)["net_tax"]) == (60000, 52000)
    assert (person(1201000)["rebate_87A"], person(1201000)["net_tax"]) == (109200, 1040)
