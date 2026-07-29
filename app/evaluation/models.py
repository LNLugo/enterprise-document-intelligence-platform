from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class EvaluationQuestion:
    """
    A single evaluation question.
    """

    id: int
    question: str
    expected_keywords: list[str]


@dataclass(slots=True)
class EvaluationResult:
    """
    Result for one evaluated question.
    """

    question: str
    answer: str

    keyword_score: float

    latency_seconds: float

    sources: int

    passed: bool


@dataclass(slots=True)
class EvaluationSummary:
    """
    Summary of an evaluation run.
    """

    dataset: Path

    total_questions: int

    passed: int

    average_keyword_score: float

    average_latency: float