"""What every reader returns."""
from typing import NamedTuple


class Found(NamedTuple):
    field: str
    label: str
    value: int | str
    page: int = 1
    text: str = ""  # the row it came from
    group: str = ""  # which bank, employer or deductor
    kind: str = "amount"
    note: str = ""  # a reason to look at it even if both readers agree

    @property
    def key(self) -> tuple[str, str]:
        return self.field, self.group


class Check(NamedTuple):
    """The document's own sums, such as quarters adding up to the total."""
    text: str
    passed: bool
    fields: tuple[str, ...]  # looked at again if the sum fails
    group: str | None = None


class Extract(NamedTuple):
    found: list[Found]
    checks: list[Check]
