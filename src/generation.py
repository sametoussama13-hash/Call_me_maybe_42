from llm_sdk import Small_LLM_Model
from .parsing_file.parsing import Config
import numpy


def generation(model: Small_LLM_Model,
               ids: list[int],
               config: Config,
               max_tokens: int) -> str:
    """Genration function."""
    context: str = ""
    result: list[int] = []
    for _ in range(max_tokens):
        scores: list[float] = model.get_logits_from_input_ids(ids)
        while True:
            position: int = int(numpy.argmax(scores))
            candidat: str = (context + model.decode([position])).lstrip()
            if (context != candidat
               and constrain(candidat, config)):
                context = candidat
                break
            scores[position] = float("-inf")
        ids.append(position)
        result.append(position)
        if is_complet(context, config):
            break
    return (model.decode(result)).lstrip()


def constrain(context: str, config: Config) -> bool:
    """Constrain anser IA function."""
    for function in config.functions:
        if function.name.startswith(context):
            return True
    return False


def is_complet(context: str, config: Config) -> bool:
    """Is complet function."""
    for function in config.functions:
        if function.name == context:
            return True
    return False
