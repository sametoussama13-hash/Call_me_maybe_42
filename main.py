# import sys
from pathlib import Path
from llm_sdk import Small_LLM_Model
from src import Input, parsing

path_function = Path("attachments_project_ai/data/input/"
                     "function_calling_tests.json")
path_prompt = Path("attachments_project_ai/data/input/"
                   "functions_definition.json")


def main() -> None:
    input: Input = parsing(path_function, path_prompt)
    print(input)
    # model: Small_LLM_Model = Small_LLM_Model(device="cpu")
    # encoded = model.encode(" oussama")

    # ids = encoded[0].tolist()
    # print(ids)
    # print(model.decode(ids))


if __name__ == "__main__":
    main()
