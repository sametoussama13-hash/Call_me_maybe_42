from pydantic import BaseModel, ConfigDict, model_validator, ValidationError
from .parsing_type import TypeParameter
import sys


class Parameters(BaseModel):
    """Class parameters."""

    model_config = ConfigDict(extra="allow")

    @model_validator(mode="before")
    @classmethod
    def handle_field(cls, data: dict[str, str]) -> dict[str, TypeParameter]:
        """Handle field."""
        try:
            for key, value in data.items():
                data[key] = TypeParameter(value)
            return data
        except ValidationError as e:
            print(f"parameters error: {e}")
            sys.exit(1)
