"""The engine against the department's own ITR-2 Excel utility, line by line, on invented taxpayers."""
import random
from datetime import date, timedelta
from pathlib import Path

import pytest

from prosperr.engine import compute_itr2
from prosperr.itr2.sale_models import Sale
from prosperr.itr2.sales import gain_on
from tests.helpers import tp2
from tests.invented import itr2_taxpayer
from tests.invented_gains import with_everything, with_gains, with_minimum_tax
from tests.official_utility.formulas import Workbook
from tests.official_utility.itr2 import differences
from tests.official_utility.itr2_sales import listed_share_gain, long_term_land_gain, short_term_land_gain

FILE = Path(__file__).parent.parent / "reference/cbdt/utilities/ITR2_AY_26-27_V1.5.zip"
pytestmark = [pytest.mark.skipif(not FILE.exists(), reason="the official utility is not in reference/"), pytest.mark.usefixtures("portal")]


def long_term_gain(amount):
    return dict(kind="unlisted_shares", term="long", sale_price=amount, cost=0)


@pytest.fixture(scope="module")
def utility():
    return Workbook(FILE)


@pytest.mark.parametrize("seed", range(3))
def test_every_line_matches(utility, seed):
    rng = random.Random(seed)
    for _ in range(100):
        t = itr2_taxpayer(rng)
        result = compute_itr2(t)
        for r in (result["new_regime"], result["old_regime"]):
            assert not differences(utility, t, r), t.model_dump_json(exclude_defaults=True)


def test_a_wrong_figure_is_noticed(utility):
    t = tp2(6000000)
    r = compute_itr2(t)["new_regime"]
    assert differences(utility, t, r) == {}
    assert set(differences(utility, t, {**r, "surcharge": r["surcharge"] + 1})) == {"surcharge"}


@pytest.mark.parametrize("regime, t, line, published, ours", [
    # Exemption at age 60 to 79 is Rs 3 lakh in the old regime (FA 2026 s.2(2) table). One cell has 4 lakh, so it charges nothing.
    ("old_regime", tp2(400000, date_of_birth="1960-06-15", agricultural_income=1000000), "tax_with_cess", 0, 2600),
    # Marginal relief with agricultural income: tax on Rs 50 lakh is worked out at old-regime rates in the new regime.
    ("new_regime", tp2(5175000, agricultural_income=300000), "surcharge", 118500, 70000),
    # Marginal relief with agricultural income: surcharge on Rs 1 crore leaves out the tax on that income. By hand: tax is
    # 29,10,000 and cannot exceed 28,80,000 + 2,88,000 + 1,00,000 with surcharge.
    ("old_regime", tp2(10150000, agricultural_income=300000), "surcharge", 351250, 358000),
    # Marginal relief with a rebate: tax on Rs 50 lakh leaves out the rebate. By hand: 4,76,250 cannot exceed 4,75,000 + 10,000.
    ("new_regime", tp2(1275000, sales=[long_term_gain(3810000)]), "surcharge", 47625, 8750),
    # New regime: the 15% limit is for any dividend (FA 2026 s.2(4) table row 10). A non-resident's flat-rate dividend gets 25%.
    ("new_regime", tp2(0, salaries=[], residence="non_resident", other_sources=dict(dividend=30000000)), "surcharge", 1500000, 900000),
    # The cell with the 10% rate for a business trust's dividend to a non-resident (s.194LBA) is empty.
    ("new_regime", tp2(0, salaries=[], residence="non_resident", other_sources=dict(
        flat_rate_income=[dict(kind="dividend_business_trust", amount=1000000)])), "tax_after_rebate", 0, 100000),
    # Marginal relief on minimum tax: tax on Rs 50 lakh is worked out on the whole income. By hand: 9,25,000 + 10,000, and cess.
    ("old_regime", tp2(350000, other_sources=dict(other=300000), deductions=dict(
        section_80qqb=300000, claim_royalties_despite_minimum_tax=True), sales=[long_term_gain(4410000)]), "net_tax", 974324, 972400),
    # Unexplained income just above Rs 5 crore: its 25% surcharge is counted twice. By hand: tax and surcharge on 5 crore are
    # 1,33,12,500 + 25% and 30,00,000 + 25%, that is 2,03,90,625. With 1,00,000 more, less tax of 1,63,72,500.
    ("old_regime", tp2(45050000, other_sources=dict(flat_rate_income=[dict(kind="unexplained", amount=5100000)])), "surcharge", 4868125, 4118125),
    # New regime, total income just above Rs 5 crore and salary just above Rs 2 crore: relief at Rs 5 crore, which s.2(5) table row 6
    # does not have. By hand: 25% of 55,83,000 and 15% of 37,34,375.
    ("new_regime", tp2(20085000, sales=[dict(kind="listed_equity", term="long", sale_price=30000000, cost=0)]), "surcharge", 1404156, 1955906),
    # Rs 12.63 lakh at slab rates: the rebate is larger on Rs 50 lakh than on the whole income, so relief takes all the surcharge.
    ("new_regime", tp2(1337750, sales=[dict(kind="listed_equity", term="long", sale_price=3788250, cost=0)]), "surcharge", 50012, 0)])
def test_where_the_utility_does_not_follow_the_act(utility, regime, t, line, published, ours):
    r = compute_itr2(t)[regime]
    assert r[line] == ours
    assert differences(utility, t, r, as_published=True)[line] == (published, ours)
    assert differences(utility, t, r) == {}


@pytest.mark.parametrize("seed", range(3))
def test_gains_losses_and_flat_rates_match(utility, seed):
    """Seed 2 has non-residents."""
    rng = random.Random(seed)
    for _ in range(100):
        t = with_gains(rng, resident=seed < 2)
        result = compute_itr2(t)
        for r in (result["new_regime"], result["old_regime"]):
            assert not differences(utility, t, r), t.model_dump_json(exclude_defaults=True)


def test_each_sale_matches_the_gains_sheets(utility):
    rng = random.Random(5)
    for _ in range(300):
        price, old = rng.randrange(1, 9000000), rng.random() < 0.7
        common = dict(sold_on=date(2025, 4, 1) + timedelta(days=rng.randrange(365)), sale_price=price, cost=rng.randrange(price * 2),
                      transfer_expenses=rng.randrange(1 + price // 20))
        share = Sale(kind="listed_equity", bought_on="2016-01-01", fair_value_2018=rng.randrange(price * 2), **common)
        assert gain_on(share, True, 0, []).amount == listed_share_gain(utility, share)
        bought = date(2001, 4, 1) + timedelta(days=rng.randrange(8000)) if old else date(2024, 8, 1)
        common["cost"] //= 4
        land = Sale(kind="land_or_building", bought_on=bought, stamp_value=price * rng.randrange(90, 125) // 100, improvements=[
            dict(spent_on=max(bought, date(2012, 5, 1)), amount=rng.randrange(1 + price // 10)) for _ in range(rng.randrange(3))], **common)
        ours = gain_on(land, True, 0, [])
        if ours.pool == "short_term_slab":
            assert ours.amount == short_term_land_gain(utility, land)
        else:
            assert (ours.amount, ours.tax_to_ignore) == long_term_land_gain(utility, land), land


def test_half_a_rupee_of_indexed_cost_is_rounded_up(utility):
    """2,40,405 x 376 / 240 is 3,76,634.5."""
    land = Sale(kind="land_or_building", bought_on="2015-02-20", sold_on="2025-10-19", sale_price=7130332, stamp_value=8057275, cost=3057450,
                transfer_expenses=222271, improvements=[dict(spent_on="2015-02-20", amount=93311), dict(spent_on="2015-02-20", amount=240405)])
    ours = gain_on(land, True, 0, [])
    assert (ours.amount, ours.tax_to_ignore) == long_term_land_gain(utility, land) == (4443838, 51045)


def test_startup_shares_with_a_loss_and_an_earlier_house_loss(utility):
    """The earlier loss uses up the house income, so this year's loss from other sources goes against salary."""
    t = tp2(1922584, house_properties=[dict(kind="let_out", annual_rent=100000)], other_sources=dict(other=453241, other_expenses=937587),
            losses_brought_forward=[dict(assessment_year="2025-26", return_filed_on_time=True, house_property=88796)],
            startup_shares=dict(value_taxed_this_year=1784202))
    result = compute_itr2(t)
    for r in (result["new_regime"], result["old_regime"]):
        assert r["startup_share_tax_put_off"] and differences(utility, t, r) == {}


@pytest.mark.parametrize("seed", range(2))
def test_minimum_tax_and_startup_shares_match(utility, seed):
    rng = random.Random(seed)
    for _ in range(100):
        t = with_minimum_tax(rng)
        result = compute_itr2(t)
        for r in (result["new_regime"], result["old_regime"]):
            assert not differences(utility, t, r), t.model_dump_json(exclude_defaults=True)


@pytest.mark.parametrize("seed", range(3))
def test_every_status_and_shared_income_match(utility, seed):
    rng = random.Random(seed)
    for _ in range(100):
        t = with_everything(rng)
        result = compute_itr2(t)
        for r in (result["new_regime"], result["old_regime"]):
            assert not differences(utility, t, r), t.model_dump_json(exclude_defaults=True)
