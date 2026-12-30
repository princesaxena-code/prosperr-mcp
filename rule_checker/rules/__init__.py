"""The rules to check. The agent sees `question`, `inputs` and `output`, so none of them may give away our reading of the law, such as a limit.
`run` gives the engine's result for one case. `ours` is the source we noted for the rule; only the report shows it."""
from .base import Rule
from .business import BUSINESS
from .deductions import DEDUCTIONS
from .gains import GAINS
from .income import INCOME
from .losses import LOSSES
from .people import PEOPLE
from .returns import RETURNS
from .tax import TAX
from .trial import TRIAL

RULES_TO_CHECK: list[Rule] = [*TRIAL, *INCOME, *DEDUCTIONS, *TAX, *GAINS, *LOSSES, *PEOPLE, *RETURNS, *BUSINESS]
BY_ID = {r.id: r for r in RULES_TO_CHECK}
