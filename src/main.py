from .parsing_file.parsing import Config, parsing
from . import args_parser, generation
import argparse
from llm_sdk import Small_LLM_Model
from .build_prompt import build_prompt


def main() -> None:
    args: argparse.Namespace = args_parser()
    config: Config = parsing(args)
    model: Small_LLM_Model = Small_LLM_Model(device="cpu")
    for prompt in config.prompts:
        encoded = model.encode(build_prompt(config.functions, prompt.prompt))
        ids = encoded[0].tolist()
        print(generation(model, ids, config, max_tokens=30))
