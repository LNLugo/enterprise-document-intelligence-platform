from dataclasses import dataclass


@dataclass(slots=True)
class ChatResult:
    """
    Result returned from the language model.
    """

    answer: str

    prompt_tokens: int

    completion_tokens: int

    total_tokens: int