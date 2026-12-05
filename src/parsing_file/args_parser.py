import argparse


def args_parser() -> argparse.Namespace:
    """Get arguments."""
    parse: argparse.ArgumentParser = argparse.ArgumentParser()
    parse.add_argument("--functions_definition",
                       default="data/input/functions_definition.json")
    parse.add_argument("--input",
                       default="data/input/function_calling_tests.json")
    parse.add_argument("--output",
                       default="data/output/function_calling_results.json")
    return parse.parse_args()
