"""Rules added for full ITR-1 coverage. Expected figures are worked out by hand."""
import pytest
from pydantic import ValidationError

from prosperr.engine import compute_itr1
from tests.helpers import new, old, tp


def ded(r, key): return r["deductions_chapter_via"].get(key, 0)


def test_hra_old_regime_full_case():
    t = tp(1200000, {"basic_plus_da": 600000, "hra_received": 240000, "rent_paid": 240000, "metro": True, "professional_tax": 2500},
           other_sources={"savings_interest": 15000},
           deductions={"section_80c": 200000, "section_80ccd1b": 50000, "section_80d_self_family": 30000})
    r = old(t)
    assert r["salary"]["hra_exemption"] == 180000  # rent less 10% of basic is the lowest
    assert (r["gross_total_income"], r["total_income"], r["net_tax"]) == (982500, 747500, 64480)
    assert new(t)["salary"]["hra_exemption"] == 0


@pytest.mark.parametrize("metro,expected", [(True, 300000), (False, 240000)])
def test_hra_metro_and_non_metro(metro, expected):
    t = tp(1500000, {"basic_plus_da": 600000, "hra_received": 300000, "rent_paid": 500000, "metro": metro})
    assert old(t)["salary"]["hra_exemption"] == expected


def test_hra_is_zero_when_rent_is_low():
    t = tp(1500000, {"basic_plus_da": 600000, "hra_received": 300000, "rent_paid": 50000})
    assert old(t)["salary"]["hra_exemption"] == 0


def test_ltcg_counts_in_new_regime_rebate_limit():
    r = new(tp(1275000, ltcg_112a=125000))  # s.87A looks at total income. Tax of 60,000 is less than the 1,25,000 above Rs 12 lakh
    assert (r["gross_total_income"], r["total_income"], r["net_tax"]) == (1325000, 1325000, 62400)


def test_ltcg_counts_in_old_regime_rebate_limit():
    assert old(tp(550000))["net_tax"] == 0
    r = old(tp(550000, ltcg_112a=10000))
    assert (r["rebate_87A"], r["net_tax"]) == (0, 13000)


def test_ltcg_is_inside_the_50_lakh_limit():
    assert new(tp(5075000))["net_tax"] == 1123200
    assert not new(tp(5075000, ltcg_112a=100000))["usable"]


def test_80d_shared_preventive_limit():
    d = {"section_80d_self_family": 23000, "preventive_checkup_self_family": 6000,
         "section_80d_parents": 40000, "preventive_checkup_parents": 4000, "parents_senior": True}
    assert ded(old(tp(1500000, deductions=d)), "80D") == 68000


def test_80d_medical_expense_only_for_seniors():
    d = {"medical_expense_self_family_senior": 60000}
    assert ded(old(tp(1500000, deductions=d)), "80D") == 0
    assert ded(old(tp(1500000, deductions=d, date_of_birth="1960-01-01")), "80D") == 50000


@pytest.mark.parametrize("d,expected", [
    ({"donations_80g_50_with_limit": 300000}, 50000),                                       # limit 1,00,000 at 50%
    ({"donations_80g_100_with_limit": 40000, "donations_80g_50_with_limit": 300000}, 70000),  # 40,000 + 50% of 60,000
    ({"donations_80g_100_no_limit": 20000, "donations_80g_50_no_limit": 20000}, 30000),
])
def test_80g(d, expected):
    assert ded(old(tp(1050000, deductions=d)), "80G") == expected


@pytest.mark.parametrize("rent,expected", [(120000, 60000), (100000, 40000), (50000, 0)])
def test_80gg(rent, expected):
    assert ded(old(tp(650000, deductions={"rent_paid_80gg": rent})), "80GG") == expected


def test_80gg_limit_is_5000_for_each_month_of_rent():
    t = tp(650000, deductions={"rent_paid_80gg": 120000, "rent_months_80gg": 6})
    assert ded(old(t), "80GG") == 30000


@pytest.mark.parametrize("category,allowed", [("state_government", 5000), ("psu", 0), ("other", 0)])
def test_entertainment_allowance_is_for_government_salary_only(category, allowed):
    r = old(tp(600000, {"employer_category": category, "basic_plus_da": 300000, "entertainment_allowance": 9000}))
    assert r["salary"]["entertainment_allowance"] == allowed
    assert any("s.16(ii)" in w for w in r["warnings"]) == (category == "psu")


def test_section_89_relief_needs_salary_or_family_pension():
    def r(**kw): return new(tp(relief_section_89=10000, **kw))
    none = r(other_sources={"other": 2000000})
    pension = r(other_sources={"other": 2000000, "family_pension": 100000})
    assert none["net_tax"] == 208000 and any("Section 89" in w for w in none["warnings"])
    assert not any("Section 89" in w for w in pension["warnings"])


def test_income_under_5a_or_89a_is_not_itr1():
    assert not compute_itr1(tp(600000, has_section_5a_or_89a_income=True))["eligible"]


def test_80gg_refused_with_hra():
    r = old(tp(650000, {"hra_received": 10000}, deductions={"rent_paid_80gg": 120000}))
    assert ded(r, "80GG") == 0 and r["warnings"]


def test_80eea_needs_24b_used_up():
    def r(interest): return old(tp(1500000, deductions={"section_80eea": 50000},
                                   house_properties=[{"kind": "self_occupied", "loan_interest": interest}]))
    assert ded(r(200000), "80EEA") == 50000
    assert ded(r(150000), "80EEA") == 0 and r(150000)["warnings"]
    with pytest.raises(ValidationError): tp(1, deductions={"section_80ee": 1, "section_80eea": 1})


def test_disability_disease_and_loans():
    r = old(tp(1500000, deductions={"section_80dd": "severe", "section_80u": "disability", "section_80ddb": 70000,
                                    "section_80e": 90000, "section_80eeb": 200000, "section_80ggc": 5000}))
    assert [ded(r, k) for k in ("80DD", "80U", "80DDB", "80E", "80EEB", "80GGC")] == [125000, 75000, 40000, 90000, 150000, 5000]
    assert new(tp(1500000, deductions={"section_80dd": "severe"}))["deductions_chapter_via"] == {"total_allowed": 0}


def test_pensioner_nps():
    t = tp(1050000, {"employer_category": "pensioner", "basic_plus_da": 500000, "employer_nps_80ccd2": 50000},
           deductions={"section_80ccd1": 250000})
    assert ded(old(t), "80C/80CCC/80CCD(1)") == 150000 and ded(old(t), "80CCD(2)") == 0


def test_agniveer_and_entertainment_allowance():
    s = {"employer_category": "central_government", "basic_plus_da": 300000, "entertainment_allowance": 9000}
    t = tp(600000, s, deductions={"section_80cch_government": 300000})
    assert ded(new(t), "80CCH") == ded(old(t), "80CCH") == 277200
    # The agniveer's own contribution, s.80CCH(1), is not allowed in the new regime: s.115BAC(2)(i).
    own = tp(600000, s, deductions={"section_80cch": 100000, "section_80cch_government": 90000})
    assert (ded(new(own), "80CCH"), ded(old(own), "80CCH")) == (90000, 190000)
    assert old(t)["salary"]["entertainment_allowance"] == 5000 and new(t)["salary"]["entertainment_allowance"] == 0


def test_unrealised_and_arrears_of_rent():
    house = {"kind": "let_out", "annual_rent": 240000, "unrealised_rent": 40000, "municipal_taxes_paid": 10000,
             "arrears_of_rent_received": 10000}
    assert new(tp(1000000, house_properties=[house]))["income_from_house_property"] == 140000


# Tax on 22 lakh is 2,60,000. TDS covers the salary part, leaving 52,000 due to dividend.
def dividend(periods, **kw):
    return new(tp(2075000, tds_tcs=208000, other_sources={"dividend": 200000, "dividend_by_period": periods}, **kw))


def test_234c_leaves_out_dividend_not_yet_received():
    assert dividend(None)["interest_234C"] == 2626 and dividend(None)["warnings"]
    paid = [{"paid_on": "2026-03-25", "amount": 52000}]
    assert dividend([0, 0, 0, 200000, 0], advance_tax=paid)["interest_234C"] == 520
    assert dividend([0, 0, 0, 0, 200000], advance_tax=paid)["interest_234C"] == 0


def test_234c_when_the_tax_on_the_dividend_was_not_paid():
    # It runs from June: 78 x 3 + 234 x 3 + 390 x 3 + 520. The utility charges only 1% on the 52,000 at the end of the year.
    for periods in ([0, 0, 0, 200000, 0], [0, 0, 0, 0, 200000]):
        r = dividend(periods)
        assert r["interest_234C"] == 2626 and any(w.startswith("Portal") and "counts from June" in w for w in r["warnings"])


def test_inconsistent_input_is_rejected():
    for bad in ({"other_sources": {"dividend": 10, "dividend_by_period": [1, 1, 1, 1, 1]}},
                {"house_properties": [{"kind": "let_out", "loan_interest": 5}]},
                {"salary": {"hra_received": 10, "rent_paid": 10}},
                {"salary": {"basic_plus_da": 200000}}):
        with pytest.raises(ValidationError): tp(100000, **bad)
