from dataclasses import dataclass


@dataclass(slots=True)
class SourceReference:
    """
    Reference to a source used to generate an answer.
    """

    document: str
    page: int
    score: float