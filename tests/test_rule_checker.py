"""The script around the rule-checking agent. The agent itself is tried with the planted mistakes, on the answers kept in rule_checker/results."""
import json

import pytest

from prosperr.common import RULES
from prosperr.years import FILES, in_year
from rule_checker.__main__ import RESULTS, check
from rule_checker.compare import Answer, in_the_law, judge, read, same
from rule_checker.mistakes import caught
from rule_checker.planted import MISTAKES, mistakes_of_the_year
from rule_checker.rules import BY_ID, RULES_TO_CHECK
from rule_checker.rules.base import SOLD, in_this_year
from rule_checker.rules.next_year import for_this_year
from rule_checker.workspace import LAW, prepare

QUOTE = {"file": "law/income_tax_act_1961.txt", "text": "87A. An assessee, being an individual resident in India, whose total income\n does not exceed five hundred thousand rupees"}
RIGHT = [(1200000, 0), (1200010, 10), (1210000, 10000), (1275000, 71250), (700000, 0)]


def answer(cases=RIGHT, **changes) -> Answer:
    return Answer.model_validate(dict(id="rebate", status="clear", rule="", quotes=[QUOTE], cases=[dict(inputs={"total_income": i}, expected=e, why="") for i, e in cases]) | changes)


@pytest.mark.parametrize("given, word", [
    (answer(), "matches"),
    (answer([*RIGHT, (1210000, 0)]), "does not match"),
    (answer(status="unclear"), "unclear"),
    (answer(RIGHT[:2]), "unclear"),  # too few cases
    (answer(quotes=[]), "unclear"),
    (answer(quotes=[QUOTE | {"text": "whose total income does not exceed nine hundred thousand rupees"}]), "unclear"),
    (answer([*RIGHT, (-5, 0)]), "unclear"),  # the engine refuses the case
    (answer([*RIGHT, (1210000, 0)], quotes=[]), "does not match"),  # a difference is never hidden behind "unclear"
])
def test_verdict(given, word):
    assert judge(BY_ID["rebate"], given).word == word


def test_quotes_count_only_from_the_law():
    ours = answer(quotes=[{"file": "our_earlier_work/worked_cases.md", "text": "anything of twenty letters or more"}]).quotes[0]
    assert in_the_law(answer().quotes[0]) and not in_the_law(ours)


def test_what_counts_as_the_same():
    assert same(100, 101) and not same(100, 102) and same(True, True)
    assert not same(True, 1) and not same(0, False) and not same("resident", "non_resident")


@pytest.mark.parametrize("year", FILES)
def test_the_folder_shows_nothing_of_ours(year, tmp_path):
    with in_year(year):
        prepare(tmp_path / "w")
        rules = for_this_year(RULES_TO_CHECK)
        files = {str(p.relative_to(tmp_path / "w")) for p in (tmp_path / "w").rglob("*") if p.is_file()}
        assert files == {*LAW[year], "INSTRUCTIONS.md", "YEAR.md", *(f"questions/{r.id}.json" for r in rules)}
        for r in rules:
            assert r.ours not in (tmp_path / "w/questions" / f"{r.id}.json").read_text()
        with pytest.raises(SystemExit):
            prepare(tmp_path / "w")


def test_questions_move_on_with_the_year():
    with in_year("2026-27"):
        asked = {r.id: r for r in for_this_year(RULES_TO_CHECK)}
        assert in_this_year({"sold_on": SOLD, "bought_on": "2015-05-01"}) == {"sold_on": "2026-08-01", "bought_on": "2015-05-01"}
    assert "1 August 2026" in asked["share_gains"].question and "section 202" in asked["share_gains"].question
    assert asked["earlier_losses"].inputs["assessment_year"].endswith("such as 2019-20, from 2018-19 to 2026-27")
    assert "tax year 2026-27" in asked["additional_tax"].question
    assert not [r.id for r in asked.values() for old in ("115BAC", "2025-", "August 2025") if old in f"{r.question} {r.inputs}"]
    assert for_this_year(RULES_TO_CHECK) is RULES_TO_CHECK


@pytest.mark.parametrize("year", FILES)
def test_every_rule_has_a_planted_mistake_and_the_engine_is_put_back(year):
    with in_year(year):
        rules = {r.id: r for r in for_this_year(RULES_TO_CHECK)}
        before = json.dumps(dict(RULES))
        assert {m.rule for m in mistakes_of_the_year()} == set(rules)
        for m in mistakes_of_the_year():
            caught(m, read(RESULTS / year / "answers", rules[m.rule]))
        assert json.dumps(dict(RULES)) == before


def test_a_mistake_no_case_reaches_is_missed():
    seven_lakh = MISTAKES[0]
    assert caught(seven_lakh, answer()) and not caught(seven_lakh, answer([(600000, 0)]))


@pytest.mark.parametrize("year", FILES)
def test_report_in_the_repository_is_up_to_date(year, tmp_path):
    with in_year(year):
        check(page=tmp_path / "r.md")
    assert (tmp_path / "r.md").read_text() == (RESULTS / year / "REPORT.md").read_text()
