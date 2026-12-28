"""A second opinion on our rules, from an agent that reads only the law.

1. `workspace.py` makes a folder with the law, the CBDT files and the questions in `rules/`. Nothing of ours is in it.
2. The agent in `.claude/agents/rule-checker.md` answers each question: the rule, quotes, and cases with the result the law gives.
3. `compare.py` checks that each quote is really in the law and runs the cases through our engine. No AI takes part in this step.
4. `mistakes.py` puts the known mistakes of `planted.py` into the engine, to see whether the agent's cases would have caught them.
5. `report.py` writes it all down.

It reports. It never changes a rule."""
