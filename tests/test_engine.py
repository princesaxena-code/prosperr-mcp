"""Expected figures are worked out by hand from the AY 2026-27 rules."""
import pytest
from pydantic import ValidationError

from prosperr.engine import age_during_year, compare_with_winman, compute_itr1, round10
from prosperr.models import Taxpayer
from tests.helpers import new, old, tp


def test_new_regime_salary_15_lakh():
    r = new(tp(1500000, tds_tcs=100000))
    assert (r["total_income"], r["tax_at_slab_rates"], r["cess"], r["net_tax"]) == (1425000, 93750, 3750, 97500)
    assert (r["refund"], r["tax_payable"]) == (2500, 0)


@pytest.mark.parametrize("gross,tax", [
    (1275000, 0),        # exactly 12 lakh: full rebate
    (1285000, 10400),    # 12.10 lakh: tax capped at the 10,000 excess, plus cess
    (1350000, 74100),    # 12.75 lakh: slab tax 71,250 is below the 75,000 excess, no relief
])
def test_new_regime_rebate_and_marginal_relief(gross, tax):
    assert new(tp(gross))["net_tax"] == tax


def test_top_slab_at_50_lakh():
    # 3,00,000 up to 24 lakh + 30% of 26 lakh = 10,80,000; plus 4% cess
    assert new(tp(5075000))["net_tax"] == 1123200


def test_above_50_lakh_is_refused():
    r = compute_itr1(tp(5200000))
    assert not r["eligible"] and "net_tax" not in r["new_regime"]


def test_old_regime_with_common_deductions():
    t = tp(1200000, {"other_exempt_allowances_old_regime_only": 120000, "professional_tax": 2400},
           house_properties=[{"kind": "self_occupied", "loan_interest": 250000}],
           other_sources={"savings_interest": 15000},
           deductions={"section_80c": 200000, "section_80d_self_family": 30000}, tds_tcs=45781)
    r = old(t)
    assert r["salary"]["income_from_salary"] == 1027600
    assert r["income_from_house_property"] == -200000
    assert (r["gross_total_income"], r["deductions_chapter_via"]["total_allowed"]) == (842600, 185000)
    assert (r["total_income"], r["tax_at_slab_rates"], r["cess"], r["net_tax"]) == (657600, 44020, 1761, 45781)
    n = new(t)
    assert (n["income_from_house_property"], n["total_income"]) == (0, 1140000)


def test_old_rebate_has_a_cliff():
    assert old(tp(550000))["net_tax"] == 0
    assert old(tp(550010))["tax_after_rebate"] == 12502


@pytest.mark.parametrize("dob,slab", [("1990-01-01", 112500), ("1960-01-01", 110000), ("1940-01-01", 100000)])
def test_old_regime_age_slabs(dob, slab):
    assert old(tp(1050000, date_of_birth=dob))["tax_at_slab_rates"] == slab


def test_age_for_1_april_birthday():
    assert age_during_year(Taxpayer(date_of_birth="1966-04-01", filing_date="2026-07-01").date_of_birth) == 60
    assert age_during_year(Taxpayer(date_of_birth="1966-04-02", filing_date="2026-07-01").date_of_birth) == 59


def test_senior_gets_80ttb_not_80tta():
    r = old(tp(500000, date_of_birth="1960-01-01", other_sources={"savings_interest": 20000, "deposit_interest": 60000}))
    assert r["deductions_chapter_via"] == {"80TTB": 50000, "total_allowed": 50000}


def test_two_form_16s_get_one_standard_deduction():
    t = Taxpayer(date_of_birth="1990-01-01", filing_date="2026-07-20",
                 salaries=[{"gross_salary": 600000}, {"gross_salary": 900000}])
    assert new(t)["total_income"] == 1425000


def test_employer_nps_limits():
    s = {"basic_plus_da": 500000, "employer_nps_80ccd2": 70000}
    t = tp(1500000, s)
    assert new(t)["deductions_chapter_via"]["80CCD(2)"] == 70000
    assert old(t)["deductions_chapter_via"]["80CCD(2)"] == 50000


def test_let_out_property():
    house = {"kind": "let_out", "annual_rent": 320000, "municipal_taxes_paid": 20000, "loan_interest": 100000}
    assert new(tp(1000000, house_properties=[house]))["income_from_house_property"] == 110000
    house["loan_interest"] = 310000  # loss of 1,00,000
    t = tp(1000000, house_properties=[house])
    assert new(t)["income_from_house_property"] == 0 and new(t)["warnings"]
    assert old(t)["income_from_house_property"] == -100000
    house["loan_interest"] = 460000  # loss of 2,50,000: excess needs carry-forward
    assert not old(tp(1000000, house_properties=[house]))["usable"]


def test_family_pension():
    t = Taxpayer(date_of_birth="1970-01-01", filing_date="2026-07-20", other_sources={"family_pension": 300000})
    assert new(t)["gross_total_income"] == 275000
    assert old(t)["gross_total_income"] == 285000


# Total income 20 lakh, net tax 2,08,000, TDS 1,08,000, so 1,00,000 is short.
def short(**kw): return tp(2075000, tds_tcs=108000, **kw)


def charges(r): return tuple(r[k] for k in ("interest_234A", "interest_234B", "interest_234C", "fee_234F"))


def test_interest_when_filed_on_time():
    r = new(short())
    assert charges(r) == (0, 4000, 5050, 0) and r["tax_payable"] == 109050


def test_interest_and_fee_when_belated():
    result = compute_itr1(short(filing_date="2026-12-21"))
    assert charges(result["new_regime"]) == (5000, 9000, 5050, 5000)
    assert result["new_regime"]["tax_payable"] == 124050
    assert not result["old_regime"]["usable"] and result["lower_tax_regime"] == "new"


def test_self_assessment_tax_stops_interest():
    r = new(short(filing_date="2026-12-21", self_assessment_tax=[{"paid_on": "2026-07-20", "amount": 109050}]))
    assert charges(r) == (0, 4000, 5050, 5000) and r["tax_payable"] == 5000


def test_advance_tax_paid_on_time():
    paid = [("2025-06-16", 15000), ("2025-09-15", 30000), ("2025-12-15", 30000), ("2026-03-16", 25000)]
    r = new(short(advance_tax=[{"paid_on": d, "amount": a} for d, a in paid]))
    assert charges(r) == (0, 0, 0, 0) and r["tax_payable"] == 0


def test_advance_tax_12_percent_safe_harbour():
    r = new(short(advance_tax=[{"paid_on": "2025-06-10", "amount": 12000}, {"paid_on": "2025-09-10", "amount": 88000}]))
    assert r["interest_234C"] == 0


def test_senior_has_no_advance_tax_interest():
    assert charges(new(short(date_of_birth="1960-01-01"))) == (0, 0, 0, 0)


def test_no_late_fee_below_exemption():
    assert new(tp(450000, filing_date="2026-12-21"))["fee_234F"] == 0
    assert new(tp(500000, filing_date="2026-12-21"))["fee_234F"] == 1000


@pytest.mark.parametrize("kw", [{"has_other_capital_gains_or_losses": True}, {"ltcg_112a": 125001}, {"is_company_director": True}, {"filing_date": "2027-01-05"},
                                {"agricultural_income": 6000}])
def test_out_of_scope_is_refused(kw):
    r = compute_itr1(tp(1000000, **kw))
    assert not r["eligible"] and r["issues"] and "new_regime" not in r


def test_bad_input_is_rejected():
    with pytest.raises(ValidationError): tp(-1)
    with pytest.raises(ValidationError): tp(1000, pan="x")


def test_rounding():
    assert [round10(x) for x in (4, 5, 15, -5, -4)] == [0, 10, 20, -10, 0]


def test_compare_with_winman():
    t = tp(1500000, tds_tcs=100000)
    good = {"total_income": 1425000, "net_tax": 97500, "refund": 2500}
    assert compare_with_winman(t, "new", good)["match"]
    r = compare_with_winman(t, "new", {**good, "net_tax": 97000})
    assert not r["match"] and r["differences"] == [{"line": "net_tax", "prosperr": 97500, "winman": 97000, "difference": 500}]
    with pytest.raises(ValueError): compare_with_winman(t, "new", {"typo": 1})


@pytest.mark.parametrize("born,extra,fee", [
    ("1990-06-15", {"tds_tcs": 24999}, 0),
    ("1990-06-15", {"tds_tcs": 25000}, 1000),   # Rule 12AB(iii)
    ("1960-06-15", {"tds_tcs": 49999}, 0),
    ("1960-06-15", {"tds_tcs": 50000}, 1000),   # Rs 50,000 from age 60
    ("1990-06-15", {"meets_other_filing_condition": True}, 1000),
])
def test_late_fee_below_the_exemption_limit_when_a_return_is_compulsory(born, extra, fee):
    assert new(tp(300000, date_of_birth=born, filing_date="2026-12-21", **extra))["fee_234F"] == fee
    assert new(tp(300000, date_of_birth=born, **extra))["fee_234F"] == 0   # filed on time
