"""What every input model is made of."""
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

Rupees = Annotated[int, Field(ge=0)]


class Base(BaseModel):
    model_config = ConfigDict(extra="forbid")
