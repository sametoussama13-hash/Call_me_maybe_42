from pydantic import BaseModel, Field, TypeAdapter
from .parsing_type import TypeParameter
from ..outils import read_json
from pathlib import Path
from typing import Any


class Function(BaseModel):
    """Class Function."""

    name: str = Field(...)
    description: str = Field(...)
    parameters: dict[str, TypeParameter] = Field(...)
    returns: TypeParameter = Field(...)


def parsing_func(path: Path) -> list[Function]:
    """Parsing function."""
    adapter = TypeAdapter(list[Function])
    func_json: Any = read_json(path)
    return adapter.validate_python(func_json)
