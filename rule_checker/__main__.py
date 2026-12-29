"""python -m rule_checker prepare YEAR FOLDER: makes the folder for the agent. YEAR is when the income was earned: 2025-26 or 2026-27.
python -m rule_checker check YEAR [ANSWERS] [REPORT]: compares its answers with the engine and writes the report. It ends with 1 if a rule does not match."""
import sys
from pathlib import Path

from prosperr.years import FILES, current_year, in_year

from .compare import judge, read
from .mistakes import caught
from .planted import mistakes_of_the_year
from .report import report
from .rules import RULES_TO_CHECK
from .rules.next_year import for_this_year
from .workspace import prepare

RESULTS = Path(__file__).parent / "results"  # a folder for each year


def check(answers: Path | None = None, page: Path | None = None) -> int:
    """For the current year."""
    here = RESULTS / current_year()
    answers, page = answers or here / "answers", page or here / "REPORT.md"
    verdicts = [judge(r, read(answers, r)) for r in for_this_year(RULES_TO_CHECK)]
    by_rule = {v.rule.id: v.answer for v in verdicts}
    tried = [(m, caught(m, by_rule[m.rule])) for m in mistakes_of_the_year()]
    page.write_text(report(verdicts, tried))
    for v in verdicts:
        print(f"{v.word:15} {v.rule.name}: {sum(o.agrees for o in v.outcomes)} of {len(v.outcomes)} cases, {len(v.not_found)} quotes not found")
    for m, ok in tried:
        print(f"{'caught' if ok else 'MISSED':15} {m.rule}: {m.name}")
    return int(any(v.word == "does not match" for v in verdicts))


def main(words: list[str]) -> int:
    match words:
        case ["prepare", year, folder] if year in FILES:
            with in_year(year):
                made = prepare(Path(folder))
            print(f"{len(made)} questions in {folder}. Now ask the rule-checker agent to answer them")
            return 0
        case ["check", year, *paths] if year in FILES and len(paths) < 3:
            with in_year(year):
                return check(*map(Path, paths))
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
