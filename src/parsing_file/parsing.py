import sys
from pathlib import Path
from pydantic import BaseModel, Field, ValidationError
from . import parsing_prompt, Prompt, Function, parsing_func


class Input(BaseModel):
    """Calss Input."""

    prompts: list[Prompt] = Field(...)
    functions: list[Function] = Field(...)


def parsing(path_function: Path, path_prompt: Path) -> Input:
    try:
        prompt_list: list[Prompt] = parsing_prompt(path_prompt)
        func_list: list[Function] = parsing_func(path_function)
        return Input(prompts=prompt_list, functions=func_list)

    except ValidationError as e:
        print(e)
        sys.exit(1)
