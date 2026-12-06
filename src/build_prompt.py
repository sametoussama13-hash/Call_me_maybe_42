from .parsing_file.parsing_function.parsing_function import Function


def build_prompt(functions: list[Function], prompt: str) -> str:
    """Build functions."""
    list_functions: str = build_function(functions)
    return ("You are a function calling assistant."
            "Choose the function that best answers the user's"
            "question, using only the functions listed below.\n"
            f"Functions:\n {list_functions}"
            f"Question: {prompt}\n"
            "Function:")


def build_function(functions: list[Function]) -> str:
    """Build functions."""
    result: str = ""
    for function in functions:
        result += (f"- {function.name} ({build_parameters(function)}):"
                   f" {function.description}\n")
    return result


def build_parameters(function: Function) -> str:
    """Build parameters."""
    result: list[str] = []
    for key, value in function.parameters.items():
        result.append(f"{key}: {value.type}")
    return ", ".join(result)
