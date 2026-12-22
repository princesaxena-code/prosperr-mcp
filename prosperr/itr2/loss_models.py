"""Input for losses of earlier years."""
from typing import Literal

from pydantic import Field, model_validator

from ..models import Base, Rupees

YEARS = tuple(f"{y}-{(y + 1) % 100:02d}" for y in range(2018, 2026))


class EarlierLoss(Base):
    """Losses first computed for one earlier assessment year and still unused (Schedule CFL of last year's return)."""
    assessment_year: Literal[*YEARS]
    return_filed_on_time: bool = Field(description="The return for that year was filed by its due date. Needed for all but the house loss (s.80).")
    house_property: Rupees = 0
    from_own_use_interest: Rupees = Field(0, description="Part of the house loss that came from home loan interest on a self-occupied house. The new regime does not allow it.")
    short_term: Rupees = Field(0, description="Short-term capital loss.")
    long_term: Rupees = Field(0, description="Long-term capital loss.")
    race_horses: Rupees = Field(0, description="Loss from owning and maintaining race horses.")

    @model_validator(mode="after")
    def _check(self):
        if self.from_own_use_interest > self.house_property:
            raise ValueError("from_own_use_interest is part of house_property")
        return self
