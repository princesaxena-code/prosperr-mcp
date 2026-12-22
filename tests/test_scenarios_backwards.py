"""Real-life cases, first with facts missing, then complete. Each final tax is then worked backwards, by code that shares nothing with the
engine: from net tax to the tax before cess, from that to the income that gives it, and from the income to the figures entered."""
from fractions import Fraction as F

import pytest

from prosperr.engine import compute_itr1, compute_itr2
from tests.helpers import tp, tp2
from tests.test_review import FORM16, HOME, ITR1, ITR2, LAND, OLD_SHARE, SALARY, ids

NEW = [(400000, 0), (800000, 5), (1200000, 10), (1600000, 15), (2000000, 20), (2400000, 25), (None, 30)]
OLD = [(250000, 0), (500000, 5), (1000000, 20), (None, 30)]


def income_for(tax, slabs):
    """The income on which the slabs give this tax."""
    lower, sofar = 0, F(0)
    for upper, rate in slabs:
        step = F(upper - lower) * rate / 100 if upper else None
        if rate and (upper is None or tax <= sofar + step):
            return lower + (tax - sofar) * 100 / rate
        lower, sofar = upper or lower, sofar + (step or 0)


def backwards(net_tax, slabs, other_tax=0, surcharge=0):
    """Slab income from net tax. `other_tax` is tax at flat rates, and surcharge a percentage."""
    return income_for(F(net_tax) * 100 / 104 * 100 / (100 + surcharge) - other_tax, slabs)


def close(a, b, within=30): return abs(a - b) <= within  # a rupee of tax at 5% is 20 of income, and total income is rounded to 10


def ask_then_answer(compute, first, complete, expected):
    """The first try must be a draft that asks for `expected`; the complete one must be final."""
    draft, final = compute(first), compute(complete)
    assert not draft["final"] and expected <= ids(draft), ids(draft)
    assert final["final"], (final["questions"], final["doubts"])
    return draft, final


def test_salaried_person_who_forgot_interest_and_deductions():
    kw = {**ITR1, "tds_tcs": 97500}
    first = tp(1500000, SALARY, **{k: v for k, v in kw.items() if k not in ("other_sources", "deductions")})
    complete = tp(1500000, SALARY, **kw | dict(other_sources=ITR1["other_sources"] | dict(savings_interest=20000, deposit_interest=80000),
                                               deductions=dict(section_80c=150000, section_80d_self_family=20000)))
    _, r = ask_then_answer(compute_itr1, first, complete, {"other_income", "deductions"})
    assert close(backwards(r["new_regime"]["net_tax"], NEW), 1500000 - 75000 + 100000)
    assert close(backwards(r["old_regime"]["net_tax"], OLD), 1500000 - 50000 + 100000 - 150000 - 20000 - 10000)  # 80TTA stops at 10,000
    assert r["new_regime"]["tax_payable"] == round(r["new_regime"]["total_liability"] - 97500, -1)


def test_land_sold_below_its_stamp_value():
    first = tp2(1500000, SALARY, **ITR2 | dict(sales=[LAND | dict(stamp_value=0)], tds_tcs=700000))
    complete = tp2(1500000, SALARY, **ITR2 | dict(sales=[LAND | dict(stamp_value=7000000)], tds_tcs=700000))
    draft, r = ask_then_answer(compute_itr2, first, complete, {"stamp_value:1"})
    assert (draft["new_regime"]["net_tax"], r["new_regime"]["net_tax"]) == (213783, 679250)
    # Total income 54.25 lakh, so 10% surcharge, less relief at Rs 50 lakh. Gain 40 lakh at 12.5%, against 20% on the indexed gain:
    # cost 30 lakh in 2015-16 is 30,00,000 x 376 / 254 now.
    gain, indexed = 7000000 - 3000000, 7000000 - F(3000000 * 376, 254)
    land_tax = min(gain * F(125, 1000), indexed * F(20, 100))
    n = r["new_regime"]
    assert (n["surcharge"], n["total_income"]) == (n["surcharge_before_relief"] - n["marginal_relief"], 1425000 + gain)
    before_surcharge = F(n["net_tax"]) * 100 / 104 - n["surcharge"]
    assert close(income_for(before_surcharge - land_tax, NEW), 1500000 - 75000)
    assert abs(n["surcharge_before_relief"] - (93750 + land_tax) / 10) <= 1


def test_old_shares_without_the_2018_price():
    first = tp2(1500000, SALARY, **ITR2 | dict(sales=[{k: v for k, v in OLD_SHARE.items() if k != "fair_value_2018"}], tds_tcs=400000))
    complete = tp2(1500000, SALARY, **ITR2 | dict(sales=[OLD_SHARE], tds_tcs=400000))
    draft, r = ask_then_answer(compute_itr2, first, complete, {"price_2018:1"})
    assert (draft["new_regime"]["net_tax"], r["new_regime"]["net_tax"]) == (761476, 406250)
    gain_tax = F(5000000 - 2500000 - 125000) * 125 / 1000  # 12.5% above Rs 1.25 lakh
    assert close(backwards(406250, NEW, gain_tax), 1500000 - 75000)


def test_two_old_shares_given_as_one_total():
    a, b = dict(sale_price=1000000, cost=100000, fair_value_2018=900000), dict(sale_price=1000000, cost=1500000, fair_value_2018=200000)
    share = dict(kind="listed_equity", bought_on="2015-05-01", sold_on="2025-09-01")
    total = dict(kind="listed_equity", term="long", **{k: a[k] + b[k] for k in a})
    first = tp2(3000000, SALARY, **ITR2 | dict(sales=[total], tds_tcs=475800))
    complete = tp2(3000000, SALARY, **ITR2 | dict(sales=[share | a, share | b], tds_tcs=475800))
    draft, r = ask_then_answer(compute_itr2, first, complete, {"price_2018_total:1"})
    assert (draft["new_regime"]["net_tax"], r["new_regime"]["net_tax"]) == (511550, 475800)
    # A gains 1 lakh over its 2018 price; B loses 5 lakh against its cost. The loss of 4 lakh goes to next year, and only salary is taxed.
    assert close(backwards(475800, NEW), 3000000 - 75000)
    assert r["new_regime"]["losses_carried_forward"]["long_term"] == 400000


def test_retired_person_with_too_much_gratuity_exempt():
    s = dict(gross_salary=7000000, employer_category="other", hra_received=0, exempt_allowances_both_regimes=6000000)
    first = tp2(0, salaries=[s], **ITR2 | dict(tds_tcs=1099800))
    complete = tp2(0, salaries=[s | dict(retirement_pay=dict(gratuity=6000000))], **ITR2 | dict(tds_tcs=1099800))
    draft, r = ask_then_answer(compute_itr2, first, complete, {"exempt_salary:1"})
    assert (draft["new_regime"]["net_tax"], r["new_regime"]["net_tax"]) == (0, 1099800)
    assert close(backwards(1099800, NEW), 7000000 - 2000000 - 75000)


def test_same_form_16_twice_then_removed():
    first = tp(0, salaries=[FORM16, FORM16], **ITR1)
    draft, r = ask_then_answer(compute_itr1, first, tp(0, salaries=[FORM16], **ITR1), {"repeated_salaries", "tds_low"})
    assert (draft["new_regime"]["net_tax"], r["new_regime"]["net_tax"]) == (475800, 97500)
    assert close(backwards(97500, NEW), 1500000 - 75000)


@pytest.mark.parametrize("house_value, old_tax", [(4400000, 148200), (6000000, 195000)])
def test_home_buyer_claiming_80eea(house_value, old_tax):
    home = [HOME | dict(loan_interest=350000)]
    loan = dict(sanctioned_on="2020-06-01", loan_amount=4000000, house_value=house_value, owned_a_house_then=False)
    first = tp(1500000, SALARY, **ITR1 | dict(house_properties=home, deductions=dict(section_80eea=150000)))
    complete = tp(1500000, SALARY, **ITR1 | dict(house_properties=home, deductions=dict(section_80eea=150000, home_loan=loan)))
    _, r = ask_then_answer(compute_itr1, first, complete, {"home_loan"})
    allowed = 150000 if house_value <= 4500000 else 0
    assert r["old_regime"]["net_tax"] == old_tax and close(backwards(old_tax, OLD), 1500000 - 50000 - 200000 - allowed)


def test_foreign_shares_send_the_person_to_itr2():
    first = tp(1500000, SALARY, **{k: v for k, v in ITR1.items() if k != "has_foreign_assets_or_income"})
    assert ids(compute_itr1(first)) == {"form"}
    said_yes = compute_itr1(tp(1500000, SALARY, **ITR1 | dict(has_foreign_assets_or_income=True)))
    assert said_yes["issues"] == ["Foreign assets or income: use ITR-2"]
    abroad = ITR2["disclosures"] | dict(has_foreign_assets=True)
    draft = compute_itr2(tp2(1500000, SALARY, **ITR2 | dict(disclosures=abroad)))
    assert ids(draft) == {"foreign_income"}
    income = dict(country="USA", kind="slab", income=100000, tax_paid=25000, treaty_country=True)
    r = compute_itr2(tp2(1500000, SALARY, **ITR2 | dict(disclosures=abroad, foreign_income=[income], other_sources=ITR2["other_sources"] | dict(dividend=100000))))
    n = r["new_regime"]
    assert r["final"] and close(backwards(n["net_tax"] + n["relief_90"], NEW), 1500000 - 75000 + 100000)
    assert n["relief_90"] == round(F(n["net_tax"] + n["relief_90"]) * 100000 / 1525000)  # Indian tax on the same income, less than 25,000


def test_salary_with_an_extra_zero():
    first = tp2(15000000, SALARY, **ITR2)
    draft, r = ask_then_answer(compute_itr2, first, tp2(1500000, SALARY, **ITR2), {"tds_low"})
    assert draft["new_regime"]["net_tax"] == 4852770 and close(backwards(r["new_regime"]["net_tax"], NEW), 1425000)


def test_rent_hra_and_own_house_in_another_city():
    s = FORM16 | dict(basic_plus_da=700000, hra_received=300000, rent_paid=360000, metro=True)
    home = [HOME | dict(loan_interest=200000)]
    first = tp(0, salaries=[s], **ITR1 | dict(house_properties=home))
    complete = tp(0, salaries=[s], **ITR1 | dict(house_properties=home, confirmed=["rent_and_own_home:1"]))
    draft, r = ask_then_answer(compute_itr1, first, complete, {"rent_and_own_home:1"})
    assert draft["old_regime"]["net_tax"] == r["old_regime"]["net_tax"]
    hra = min(300000, 360000 - 70000, 350000)
    assert close(backwards(r["old_regime"]["net_tax"], OLD), 1500000 - hra - 50000 - 200000)
