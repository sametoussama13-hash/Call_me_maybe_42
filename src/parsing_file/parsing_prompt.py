from pydantic import BaseModel, Field, TypeAdapter
from .outils import read_json
from pathlib import Path


class Prompt(BaseModel):
    """Init class prompt."""

    prompt: str = Field(...)


def parsing_prompt(path: Path) -> list[Prompt]:
    """Parsing prompt."""
    adapter: TypeAdapter[list[Prompt]] = TypeAdapter(list[Prompt])
    prompt_json = read_json(path)
    return adapter.validate_python(prompt_json)
