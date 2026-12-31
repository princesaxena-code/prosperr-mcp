"""Matching across documents, the choice of form, and turning answers into the engine's input."""
import pytest

from app.intake.build import build, none_value, put
from app.intake.form_choice import choose
from app.intake.merge import Value, merge
from app.intake.questions import QUESTIONS, asked, sales_missing, unanswered
from app.engine import compute
from app.results.compare import compare

SIMPLE = dict(date_of_birth="1990-06-15", filing_date="2026-07-20", residence="resident", business=False, fno=False, sold="none", crypto=False, foreign=False, director=False,
              unlisted=False, many_houses=False, losses=False, farm=0, special=False, rare=False)


@pytest.mark.parametrize("change, form", [
    ({}, "ITR-1"), ({"sold": "only_112a", "gain_112a": 125000}, "ITR-1"), ({"sold": "only_112a", "gain_112a": 125001}, "ITR-2"), ({"sold": "other"}, "ITR-2"),
    ({"crypto": True}, "ITR-2"), ({"foreign": True}, "ITR-2"), ({"director": True}, "ITR-2"), ({"unlisted": True}, "ITR-2"), ({"many_houses": True}, "ITR-2"),
    ({"losses": True}, "ITR-2"), ({"farm": 5000}, "ITR-1"), ({"farm": 5001}, "ITR-2"), ({"special": True}, "ITR-2"), ({"rare": True}, "ITR-2"),
    ({"residence": "non_resident"}, "ITR-2"), ({"residence": "not_ordinarily_resident"}, "ITR-2"),
    ({"fno": True}, "ITR-3"), ({"business": True, "presumptive": False}, "ITR-3"), ({"business": True, "presumptive": True}, "ITR-4"), ({"business": True, "presumptive": True, "other_business": True}, "ITR-3"),
    ({"business": True, "presumptive": True, "director": True}, "ITR-3"), ({"business": True, "presumptive": True, "fno": True}, "ITR-3")])
def test_form_by_rule_12(change, form):
    choice = choose({**SIMPLE, **change})
    assert choice.form == form and choice.reasons


def test_only_questions_that_apply_are_asked():
    assert unanswered(SIMPLE) == [] and len(unanswered({})) == len(QUESTIONS) - 4
    assert "presumptive" in [q.id for q in asked({"business": True})] and "gain_112a" in [q.id for q in asked({"sold": "only_112a"})]


def form16(tan, **fields):
    return [Value("form16", tan, k, tan, v) for k, v in fields.items()]


def tds(tan, section, paid, tax):
    return [Value("form26as", "", "paid_tds", f"{tan} {section}", paid), Value("form26as", "", "tds", f"{tan} {section}", tax)]


def test_two_employers_and_a_missing_form16():
    m = merge([*form16("AAAA11111A", gross_salary=800000, tds=20000, d80c=150000, professional_tax=1200),
               *form16("BBBB22222B", gross_salary=700000, tds=30000, d80c=150000, professional_tax=1300),
               *tds("AAAA11111A", "192", 800000, 20000), *tds("BBBB22222B", "192", 700000, 25000), *tds("CCCC33333C", "192", 90000, 900)])
    assert [s["gross_salary"] for s in m.inputs["salaries"]] == [800000, 700000, 90000]
    assert m.inputs["deductions"] == {"section_80c": 150000}  # the same investment told to both
    assert m.inputs["tds_tcs"] == 45900
    texts = " | ".join(n["text"] for n in m.notes)
    assert "BBBB22222B is ₹30,000 in Form 16 but ₹25,000" in texts and "no Form 16" in texts


def copy(file, values):
    return [v._replace(file=file) for v in values]


def test_the_same_26as_added_twice_counts_once():
    """The PDF and the text file are different files, so the upload does not refuse the second."""
    one = [*tds("AAAA11111A", "192", 800000, 20000), *tds("BBBB22222B", "194A", 5000, 500)]
    m = merge([*copy("1", one), *copy("2", one)])
    assert m.inputs["tds_tcs"] == 20500 and m.inputs["salaries"] == [{"gross_salary": 800000}]
    assert [n["level"] for n in m.notes if "copies of the Form 26AS" in n["text"]] == ["info"]


@pytest.mark.parametrize("newer_first", [True, False])
def test_an_older_26as_is_not_added_to_the_newer_one(newer_first):
    old, new = copy("1", tds("AAAA11111A", "192", 600000, 15000)), copy("2", tds("AAAA11111A", "192", 800000, 20000))
    m = merge([*new, *old] if newer_first else [*old, *new])
    assert m.inputs["tds_tcs"] == 20000
    assert [n["level"] for n in m.notes if "they differ" in n["text"]] == ["mismatch"]


def test_the_same_ais_added_twice_counts_once():
    ais = [Value("ais", "", "SFT-016(SB)", "GOOD BANK", 3000), Value("ais", "", "SFT-015", "CO LTD", 900), Value("ais", "", "advance_tax", "2025-12-12", 9000)]
    m = merge([*copy("1", ais), *copy("2", ais)])
    assert m.inputs["other_sources"] == {"savings_interest": 3000, "dividend": 900} and len(m.inputs["advance_tax"]) == 1


def test_income_reported_twice_counts_once():
    m = merge([Value("ais", "", "SFT-016(TD)", "GOOD BANK LIMITED", 50000), Value("ais", "", "TDS-194A", "GOOD BANK LTD (DELB54321C)", 50000),
               Value("ais", "", "SFT-016(TD)", "OTHER BANK", 7000), Value("ais", "", "SFT-015", "CO LTD", 900), Value("ais", "", "TDS-194", "CO LIMITED", 900)])
    assert m.inputs["other_sources"] == {"deposit_interest": 57000, "dividend": 900}


def test_one_dividend_under_two_spellings_counts_once():
    m = merge([Value("ais", "", "SFT-015", "ASK AUTO LIMITED FORMERLY ASK PRIVATE", 480), Value("ais", "", "TDS-194", "ASK AUTO", 480), Value("ais", "", "SFT-015", "OTHER CO", 480),
               Value("ais", "", "TDS-194", "THIRD CO", 75)])
    assert m.inputs["other_sources"] == {"dividend": 480 + 480 + 75}
    assert [n["level"] for n in m.notes if "two payer names" in n["text"]] == ["mismatch"]


def test_tax_of_another_year_is_not_counted():
    m = merge([Value("ais", "", "tax_of_other_year", "2024-25 2025-09-15", 45000), Value("ais", "", "advance_tax", "2025-12-12", 9000)])
    assert m.inputs["advance_tax"] == [{"paid_on": "2025-12-12", "amount": 9000}] and "self_assessment_tax" not in m.inputs
    assert any("₹45,000" in n["text"] and "2024-25" in n["text"] for n in m.notes)


def test_provident_fund_with_tax_deducted_is_not_left_out_silently():
    m = merge([*tds("AAAA11111A", "192A", 60000, 6000), Value("ais", "", "TDS-192A", "FUND", 60000)])
    assert m.inputs["tds_tcs"] == 6000 and any(n["level"] == "missing" and "₹60,000" in n["text"] for n in m.notes)


def test_buying_a_house_is_not_a_sale():
    assert "sold_property" not in merge([Value("ais", "", "TDS-194IA(P)", "SELLER", 5)]).signals
    assert "sold_property" in merge([Value("ais", "", "TDS-194IA", "BUYER", 5)]).signals


def _ais_sale(group, **amounts):
    return [Value("ais", "", f"sale_{k}", f"SFT-17-LES(M) {group}", v) for k, v in amounts.items()]


def test_sales_from_the_ais_reach_the_engine():
    m = merge([Value("ais", "", "SFT-17-LES(M)", "D", 300000), Value("ais", "", "SFT-17-OTU(M)", "D", 60000), *_ais_sale("2026-03-12 short", price=100000, cost=70000),
               *_ais_sale("2025-08-01 long 4", price=200000, cost=15000, value_2018=40000)])
    assert m.inputs["sales"] == [{"kind": "listed_equity", "sold_on": "2025-08-01", "term": "long", "sale_price": 200000, "cost": 15000, "fair_value_2018": 40000},
                                 {"kind": "listed_equity", "sold_on": "2026-03-12", "term": "short", "sale_price": 100000, "cost": 70000}]
    assert [n["text"][:7] for n in m.notes if n["level"] == "missing"] == ["₹60,000"] and "₹1,60,000" in m.signals["gain_112a"][0]
    answers = {"date_of_birth": "1990-01-01", "filing_date": "2026-07-20", "residence": "resident"}
    gains = compute("ITR-2", build("ITR-2", m.inputs, answers, []))["new_regime"]["capital_gains"]["by_rate"]
    assert sorted(gains.values()) [-2:] == [30000, 160000]
    assert "sales" not in build("ITR-1", m.inputs, answers, []) and build("ITR-2", m.inputs, {**answers, "sold": "none"}, [])["sales"] == []


def test_sales_the_ais_may_miss_are_asked_about():
    """Only when the AIS lists a sale and something was sold."""
    m = merge([Value("ais", "", "SFT-17-LES(M)", "D", 300000), Value("ais", "", "SFT-17(Pur)", "D", 999)])
    assert m.signals["more_sales"] == ["The AIS lists sales of ₹3,00,000 in all"] and any("may not list every sale" in n["text"] for n in m.notes)
    ids = lambda sold, hints: [q.id for q in asked({**SIMPLE, "sold": sold}, hints)]  # noqa: E731
    assert "more_sales" in ids("other", m.signals) and "more_sales" in ids("only_112a", m.signals)
    assert "more_sales" not in ids("none", m.signals) and "more_sales" not in ids("other", {})
    assert "more_sales" not in merge([Value("ais", "", "SFT-17(Pur)", "D", 999)]).signals
    answers = {**SIMPLE, "sold": "other", "more_sales": "missing"}
    assert sales_missing(answers, m.signals) and not sales_missing({**answers, "sold": "none"}, m.signals) and not sales_missing({**answers, "more_sales": "added"}, m.signals)


@pytest.mark.parametrize("value", [Value("ais", "", "TDS-ANN.II-HRA", "TENANT", 360000), Value("ais", "", "TDS-194I(B)", "TENANT", 360000),
                                   Value("form26as", "", "paid_tds", "AAAA11111A 194I(b)", 360000)])
def test_rent_seen_in_a_document_is_told_to_the_user(value):
    m = merge([value])
    assert any("₹3,60,000" in n["text"] and "House property" in n["text"] for n in m.notes) and "house_properties" not in m.inputs


def test_gst_sales_hint_at_a_business_but_purchases_do_not():
    assert "business" in merge([Value("ais", "", "EXC-GSTR3B", "SELF", 5)]).signals
    assert "business" not in merge([Value("ais", "", "EXC-GSTR1(P)", "SHOP", 5)]).signals


def test_signals_only_hint():
    m = merge([*tds("AAAA11111A", "194J", 400000, 40000), Value("ais", "", "SFT-17-LES(M)", "D", 5), Value("ais", "", "SFT-17(PUR)", "D", 5)])
    assert "business" in m.signals and len(m.signals["sold"]) == 1
    assert "has_business_income" not in m.inputs


def test_edits_and_none():
    out = build("ITR-1", {"salaries": [{"gross_salary": 5}]}, SIMPLE, [["salaries[1].rent_paid", 9], ["other_sources.dividend", 3], ["not_a_field", 1], ["salaries[4].rent_paid", 1]])
    assert out["salaries"] == [{"gross_salary": 5, "rent_paid": 9}] and out["other_sources"] == {"dividend": 3} and "not_a_field" not in out
    assert out["is_company_director"] is False and out["ltcg_112a"] == 0
    assert "is_company_director" not in build("ITR-1", {}, {"foreign": False}, [])  # unanswered is not a no
    assert none_value("ITR-1", "house_properties") == [] and none_value("ITR-1", "salaries[1].gross_salary") == 0
    assert none_value("ITR-2", "sales[1].previous_owner_bought_on") is None  # not a gift
    for path in ("date_of_birth", "salaries[1].basic_plus_da", "salaries[1].employer_category"):
        with pytest.raises(ValueError):
            none_value("ITR-1", path)
    target = {}
    put(target, "house_properties", [{"kind": "let_out"}])
    put(target, "house_properties[1].annual_rent", 4)
    assert target == {"house_properties": [{"kind": "let_out", "annual_rent": 4}]}


def test_comparison_never_calls_a_missing_line_matched():
    ours = {"total_income": 100000, "net_tax": 5000, "cess": 200}
    assert compare(ours, {})["state"] == "nothing_entered"
    assert compare(ours, {"total_income": 100000})["state"] == "partly_matched"
    assert compare(ours, {"net_tax": 5010})["state"] == "matched" and compare(ours, {"net_tax": 5011})["state"] == "different"
    assert compare(ours, {"net_tax": 5000, "surcharge": 1})["state"] == "different"
