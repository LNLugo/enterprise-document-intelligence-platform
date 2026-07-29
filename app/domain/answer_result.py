from dataclasses import dataclass

from app.domain.rag_trace import RAGTrace
from app.domain.source_reference import SourceReference


@dataclass(slots=True)
class AnswerResult:
    """
    Final response returned by the RAG pipeline.
    """

    question: str
    answer: str
    sources: list[SourceReference]
    latency_seconds: float
    trace: RAGTrace | None = None