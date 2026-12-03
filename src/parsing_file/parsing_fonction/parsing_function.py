from pydantic import BaseModel, ValidationError, Field, model_validator
from .parsing_type import TypeParameter
from .parsing_parameters import Parameters
from ..outils import read_json
from pathlib import Path
import sys


class Function(BaseModel):
    """Class Function."""

    name: str = Field(...)
    description: str = Field(...)
    parameters: Parameters = Field(...)
    returns: TypeParameter = Field(...)

    @model_validator(mode="before")
    @classmethod
    def handle_field(cls, data: dict[str, str]
                     ) -> dict[str, Parameters, TypeParameter]:
        try:
            for key, value in data.items():
                if key == "parameters":
                    data[key] = Parameters(**value)
                elif key == "returns":
                    data[key] = TypeParameter(**value)
            return data
        except ValidationError as e:
            print(f"function error: {e}")
            sys.exit(1)


def parsing_func(path: Path) -> list[Function]:
    """Parsing function."""
    func_list: list[Function] = []
    func_json: dict[str, str, dict[str]] = read_json(path)
    try:
        for func in func_json:
            f = Function(**func)
            func_list.append(f)
        return func_list
    except ValidationError as e:
        print(e)
        sys.exit(1)
