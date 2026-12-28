"""The folder the agent works in. It holds the law and the questions, and nothing that shows how we read them."""
import json
import shutil
from pathlib import Path

from .rules import RULES_TO_CHECK

ROOT = Path(__file__).parent.parent
REFERENCE, AGENT = ROOT / "reference", ROOT / ".claude/agents/rule-checker.md"
LAW = ["law/income_tax_act_1961.txt", "law/income_tax_act_1961_sections.tsv", "law/income_tax_rules_1962.txt", "law/income_tax_rules_1962_rules.tsv", "law/finance_act_2025.txt",
       "law/finance_act_2026.txt", "cbdt/validation_rules/itr1.txt", "cbdt/validation_rules/itr2.txt",
       "notifications/cost_inflation_index_2001_to_2025.txt", "notifications/gratuity_limit_so_1213_2019.txt", "notifications/leave_encashment_limit_press_release_2023.txt",
       "notifications/retrenchment_limit_10969_1999.txt"]


def prepare(folder: Path) -> list[Path]:
    """Writes the law and one question file for each rule. Answers of an earlier run must be moved away first."""
    if (folder / "answers").exists():
        raise SystemExit(f"{folder} was used before. Give a new folder")
    for name in LAW:
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REFERENCE / name, folder / name)
    (folder / "INSTRUCTIONS.md").write_text(AGENT.read_text().split("---\n", 2)[2])  # for a session that has not loaded the agent
    (folder / "questions").mkdir()
    (folder / "answers").mkdir()
    made = []
    for r in RULES_TO_CHECK:
        made.append(folder / "questions" / f"{r.id}.json")
        made[-1].write_text(json.dumps({"id": r.id, "question": r.question, "case_inputs": r.inputs, "expected": r.output}, indent=1))
    return made
