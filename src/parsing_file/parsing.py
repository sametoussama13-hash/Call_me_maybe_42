import sys
from pathlib import Path
from pydantic import BaseModel, Field, ValidationError
from . import parsing_prompt, Prompt, Function, parsing_func
from typing import Any
import argparse


class Input(BaseModel):
    """Class Input."""

    prompts: list[Prompt] = Field(...)
    functions: list[Function] = Field(..., min_length=1)


def parsing(args: argparse.Namespace) -> Input:
    """Parsing list prompts and list functions."""
    try:
        path_function: Path = Path(args.functions_definition)
        path_prompt: Path = Path(args.input)
        prompt_list: list[Prompt] = parsing_prompt(path_prompt)
        func_list: list[Function] = parsing_func(path_function)
        return Input(prompts=prompt_list, functions=func_list)

    except ValidationError as e:
        print(e)
        sys.exit(1)
