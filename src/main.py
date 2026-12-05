from .parsing_file.parsing import Input, parsing
from . import args_parser
import argparse
from llm_sdk import Small_LLM_Model


def main() -> None:
    args: argparse.Namespace = args_parser()
    input: Input = parsing(args)
    # print(input)
    model: Small_LLM_Model = Small_LLM_Model(device="cpu")
    encoded = model.encode(input.prompts[0].prompt)
    print("encoded: ", encoded)
    ids = encoded[0].tolist()
    print(ids)
    print(model.decode(ids[0]))
