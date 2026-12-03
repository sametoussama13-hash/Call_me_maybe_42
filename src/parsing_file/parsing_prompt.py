from pydantic import BaseModel, Field, ValidationError
from .outils import read_json
from pathlib import Path


class Prompt(BaseModel):
    """Init class prompt."""

    prompt: str = Field(...)


def parsing_prompt(path: Path) -> list[dict[str, str]]:
    """Parsing prompt."""
    prompt_list: list[Prompt] = []
    prompt_json = read_json(path)
    for prompt in prompt_json:
        try:
            p = Prompt(**prompt)
            prompt_list.append(p)
        except ValidationError as e:
            print(f"prompt error: {e}")
    return prompt_list
