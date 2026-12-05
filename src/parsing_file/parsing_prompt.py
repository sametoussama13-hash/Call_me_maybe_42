from pydantic import BaseModel, Field, TypeAdapter
from .outils import read_json
from pathlib import Path
from typing import Any


class Prompt(BaseModel):
    """Init class prompt."""

    prompt: str = Field(...)


def parsing_prompt(path: Path) -> Any:
    """Parsing prompt."""
    adapter: TypeAdapter = TypeAdapter(list[Prompt])
    prompt_json = read_json(path)
    return adapter.validate_python(prompt_json)
