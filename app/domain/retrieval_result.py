from dataclasses import dataclass
from langchain_core.documents import Document


@dataclass(slots=True)
class SearchHit:
    document: Document
    score: float


@dataclass(slots=True)
class RetrievalResult:
    query: str
    results: list[SearchHit]
    total_results: int
    latency_seconds: float