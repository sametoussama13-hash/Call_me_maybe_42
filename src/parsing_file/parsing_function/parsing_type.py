from pydantic import BaseModel, Field
from typing import Literal


class TypeParameter(BaseModel):
    """Class type."""

    type: Literal["string", "number", "boolean"] = Field(...)
