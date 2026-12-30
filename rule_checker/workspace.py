"""The folder the agent works in. It holds the law and the questions, and nothing that shows how we read them."""
import json
import shutil
from pathlib import Path

from prosperr.years import current_year

from .rules import RULES_TO_CHECK
from .rules.next_year import for_this_year

ROOT = Path(__file__).parent.parent
REFERENCE, AGENT = ROOT / "reference", ROOT / ".claude/agents/rule-checker.md"
LAW = {"2025-26": ["law/income_tax_act_1961.txt", "law/income_tax_act_1961_sections.tsv", "law/income_tax_rules_1962.txt", "law/income_tax_rules_1962_rules.tsv", "law/finance_act_2025.txt",
       "law/finance_act_2026.txt", "cbdt/validation_rules/itr1.txt", "cbdt/validation_rules/itr2.txt", "cbdt/validation_rules/itr3.txt", "cbdt/validation_rules/itr4.txt",
       "notifications/due_date_audit_cases_circular_07_2026.txt",
       "notifications/cost_inflation_index_2001_to_2025.txt", "notifications/gratuity_limit_so_1213_2019.txt", "notifications/leave_encashment_limit_press_release_2023.txt",
       "notifications/retrenchment_limit_10969_1999.txt"],
       "2026-27": ["law/income_tax_act_2025.txt", "law/income_tax_rules_2026.txt", "law/finance_act_2026.txt", "notifications/cost_inflation_index_2001_to_2025.txt", "notifications/cost_inflation_index_2026_27.txt",
                   "notifications/gratuity_limit_so_1213_2019.txt", "notifications/leave_encashment_limit_press_release_2023.txt", "notifications/retrenchment_limit_10969_1999.txt",
                   "notifications/taxation_and_other_laws_amendment_act_2026.txt"]}
ABOUT = {
    "2025-26": """**The year** is assessment year 2026-27: income from 1 April 2025 to 31 March 2026.

- `law/`: the Income-tax Act 1961 and the Income-tax Rules 1962 as amended, and the Finance Acts of 2025 and 2026. The two `.tsv` files give the lines of each section and rule, so read those lines and not the whole file. Slab rates may be in section 115BAC or a Finance Act's First Schedule.
- `cbdt/validation_rules/`: the checks the filing portal runs. They are not law. Where they differ from the Act or the Rules, follow the Act or the Rules and say so in `notes`.
- `notifications/`: limits and index numbers that the Government notified under the Act.
""",
    "2026-27": """**The year** is tax year 2026-27: income from 1 April 2026 to 31 March 2027. The Income-tax Act, 2025 governs it, not the Act of 1961. "Assessment year 2026-27" is another, earlier year: a rate or limit for it does not count here.

- `law/income_tax_act_2025.txt`: the Income-tax Act, 2025 as amended by the Finance Act, 2026, with its Schedules. `grep -nE "^ *\\[?123\\." law/income_tax_act_2025.txt` finds section 123.
- `law/income_tax_rules_2026.txt`: the Income-tax Rules, 2026.
- `law/finance_act_2026.txt`: some of its rates are for assessment year 2026-27 and some for tax year 2026-27, so look which year a passage is about.
- `notifications/`: limits and index numbers that the Government notified. Some were made under the Act of 1961: section 536 of the new Act says what happens to those.
- The questions name sections of the new Act, found by a table that may be wrong. If a section named is not the right one, use the right one and say so in `notes`.
- The filing portal's checks for this year are not out.
"""}


def prepare(folder: Path) -> list[Path]:
    """Writes the law and one question file for each rule. Answers of an earlier run must be moved away first."""
    if (folder / "answers").exists():
        raise SystemExit(f"{folder} was used before. Give a new folder")
    for name in LAW[current_year()]:
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REFERENCE / name, folder / name)
    (folder / "INSTRUCTIONS.md").write_text(AGENT.read_text().split("---\n", 2)[2])  # for a session that has not loaded the agent
    (folder / "YEAR.md").write_text(ABOUT[current_year()])
    (folder / "questions").mkdir()
    (folder / "answers").mkdir()
    made = []
    for r in for_this_year(RULES_TO_CHECK):
        made.append(folder / "questions" / f"{r.id}.json")
        made[-1].write_text(json.dumps({"id": r.id, "question": r.question, "case_inputs": r.inputs, "expected": r.output}, indent=1))
    return made
