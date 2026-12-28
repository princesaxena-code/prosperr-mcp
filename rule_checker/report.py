"""The result as a page a person, such as a chartered accountant, can go through."""
from collections import Counter

from .compare import Verdict
from .mistakes import Mistake


def _show(value) -> str:
    if isinstance(value, bool) or value is None:
        return {True: "yes", False: "no", None: "not run"}[value]
    return f"{value:,}" if isinstance(value, int) else str(value).replace("|", "/")


def _cell(text: str) -> str:
    return " ".join(text.split()).replace("|", "/")


def _section(v: Verdict) -> list[str]:
    names = list(v.rule.inputs)
    lines = [f"## {v.rule.name} ({v.rule.form}): {v.word}", "", f"**What the agent read in the law:** {_cell(v.answer.rule)}", "", f"**The source we noted:** {v.rule.ours}", "", "**Passages it relied on**", ""]
    lines += [f"- `{q.file}`{' **(not found in the file)**' if q in v.not_found else ''}: \"{_cell(q.text)}\"" for q in v.answer.quotes]
    lines += ["", f"| {' | '.join(n.replace('_', ' ') for n in names)} | Law, by the agent | Our engine | Same? | How the agent worked it out |", "|" + "---|" * (len(names) + 4)]
    for o in v.outcomes:
        same = "yes" if o.agrees else f"not run: {_cell(o.problem)}" if o.problem else "**NO**"
        lines.append(f"| {' | '.join(_show(o.case.inputs.get(n)) for n in names)} | {_show(o.case.expected)} | {_show(o.ours)} | {same} | {_cell(o.case.why)} |")
    if v.answer.notes:
        lines += ["", "**Notes from the agent**", "", *(f"- {_cell(n)}" for n in v.answer.notes)]
    return [*lines, ""]


def report(verdicts: list[Verdict], tried: list[tuple[Mistake, bool]]) -> str:
    words, cases = Counter(v.word for v in verdicts), sum(len(v.outcomes) for v in verdicts)
    found = sum(ok for _, ok in tried)
    lines = ["# Rule check", "", "An agent read only the law and worked out what each rule should give. A script then ran the same cases through our engine. "
             "The agent is an AI too: a match is a second opinion, not a sign-off by a chartered accountant.", "",
             f"- **Rules:** {', '.join(f'{n} {w}' for w, n in words.items())}", f"- **Cases:** {sum(o.agrees for v in verdicts for o in v.outcomes)} of {cases} give the same result",
             f"- **Quotes:** {sum(len(v.answer.quotes) - len(v.not_found) for v in verdicts)} of {sum(len(v.answer.quotes) for v in verdicts)} are really in the law's text",
             f"- **Planted mistakes:** {found} of {len(tried)} caught", "", "| Rule | Form | Result | Cases | Same |", "|---|---|---|---|---|"]
    lines += [f"| {v.rule.name} | {v.rule.form} | {v.word} | {len(v.outcomes)} | {sum(o.agrees for o in v.outcomes)} |" for v in verdicts]
    lines += ["", "## Would it notice a mistake?", "", "Each mistake was put into the engine for a moment. It is caught if a case that agreed no longer does.", "", "| Rule | Mistake | Caught? |", "|---|---|---|"]
    names = {v.rule.id: v.rule.name for v in verdicts}
    lines += [f"| {names[m.rule]} | {m.name}{' (we really made this one)' if m.real else ''} | {'yes' if ok else '**NO**'} |" for m, ok in tried]
    return "\n".join([*lines, "", *(line for v in verdicts for line in _section(v))]).rstrip() + "\n"
