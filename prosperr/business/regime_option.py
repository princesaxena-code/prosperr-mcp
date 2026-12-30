"""Choosing between the regimes with business income: s.115BAC(6), with Form 10-IEA (Rule 21AGA) for 2025-26."""
from datetime import date

from pydantic import Field, model_validator

from ..common import RULES, in_words
from ..models import Base


class RegimeOption(Base):
    """What was filed in Form 10-IEA. The new regime applies unless the old one is opted for in this form."""
    filed_on: date | None = Field(None, description="Date the form opting for the old regime was filed for this year.")
    old_regime_chosen_earlier: bool = Field(False, description="The form was filed for an earlier year (from AY 2024-25) while there was business income. The old regime then goes on until it is withdrawn.")
    withdrawn_earlier: bool = Field(False, description="The option was withdrawn for an earlier year, going back to the new regime.")
    withdrawn_on: date | None = Field(None, description="Date the form withdrawing the option was filed for this year.")

    @model_validator(mode="after")
    def _check(self):
        if (self.withdrawn_earlier or self.withdrawn_on) and not self.old_regime_chosen_earlier:
            raise ValueError("an option can be withdrawn only if old_regime_chosen_earlier")
        if self.withdrawn_earlier and self.withdrawn_on:
            raise ValueError("the option can be withdrawn only once: give withdrawn_earlier or withdrawn_on")
        return self

    @property
    def goes_on(self) -> bool:
        """The old regime chosen for an earlier year still applies (s.115BAC(6)(i))."""
        return self.old_regime_chosen_earlier and not self.withdrawn_earlier and not self.withdrawn_on


def _chosen_in_the_return(due: date, filed: date, warnings: list) -> str | None:
    """From April 2026: s.202(4)(a) of the new Act with Rule 136."""
    if filed > due:
        return f"The old regime had to be chosen in a return filed by {in_words(due)}"
    warnings.append("With business income, the old regime chosen in this return goes on for later years, and can be withdrawn only once")
    return None


def regime_refusal(option: RegimeOption, regime: str, due: date, filed: date, warnings: list) -> str | None:
    """Why someone with business income cannot use this regime."""
    if regime == "new":
        if option.goes_on:
            return ("The old regime chosen in Form 10-IEA for an earlier year goes on (s.115BAC(6)). To use the new regime, withdraw it in Form 10-IEA. "
                    "It can be withdrawn only once, and the old regime is then closed for as long as there is business income")
        if option.withdrawn_on and option.withdrawn_on > due:
            warnings.append(f"The option was withdrawn after {in_words(due)}. The law gives no last date for the withdrawal, but the portal may not accept it: check before filing")
        return None
    if option.goes_on:
        return None
    if option.withdrawn_earlier or option.withdrawn_on:
        return "The old regime was given up in Form 10-IEA, and cannot be chosen again while there is business income (s.115BAC(6))"
    if not RULES["old_regime_form"]:
        return _chosen_in_the_return(due, filed, warnings)
    if option.filed_on:
        return f"Form 10-IEA was filed after {in_words(due)}, so the old regime cannot be used" if option.filed_on > due else None
    if filed > due:
        return f"The old regime needs Form 10-IEA by {in_words(due)}. If it was filed by then, enter regime_option.filed_on"
    warnings.append(f"With business income, the old regime needs Form 10-IEA by {in_words(due)}, before the return. It then goes on for later years, and can be withdrawn only once")
    return None
