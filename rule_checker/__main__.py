"""python -m rule_checker prepare FOLDER: makes the folder for the agent.
python -m rule_checker check [ANSWERS] [REPORT]: compares its answers with the engine and writes the report. It ends with 1 if a rule does not match."""
import sys
from pathlib import Path

from .compare import judge, read
from .mistakes import caught
from .planted import MISTAKES
from .report import report
from .rules import RULES_TO_CHECK
from .workspace import prepare

HERE = Path(__file__).parent


def check(answers: Path = HERE / "answers", page: Path = HERE / "REPORT.md") -> int:
    verdicts = [judge(r, read(answers, r)) for r in RULES_TO_CHECK]
    by_rule = {v.rule.id: v.answer for v in verdicts}
    tried = [(m, caught(m, by_rule[m.rule])) for m in MISTAKES]
    page.write_text(report(verdicts, tried))
    for v in verdicts:
        print(f"{v.word:15} {v.rule.name}: {sum(o.agrees for o in v.outcomes)} of {len(v.outcomes)} cases, {len(v.not_found)} quotes not found")
    for m, ok in tried:
        print(f"{'caught' if ok else 'MISSED':15} {m.rule}: {m.name}")
    return int(any(v.word == "does not match" for v in verdicts))


def main(words: list[str]) -> int:
    match words:
        case ["prepare", folder]:
            made = prepare(Path(folder))
            print(f"{len(made)} questions in {folder}. Now ask the rule-checker agent to answer them")
            return 0
        case ["check", *paths] if len(paths) < 3:
            return check(*map(Path, paths))
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
