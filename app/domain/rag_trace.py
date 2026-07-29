from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class RAGTrace:
    """
    Telemetry collected for a RAG request.
    """

    trace_id: str

    timestamp: datetime

    question: str

    model: str

    embedding_model: str

    retrieval_latency: float

    generation_latency: float

    total_latency: float

    retrieved_chunks: int

    unique_documents: int

    prompt_tokens: int

    completion_tokens: int

    total_tokens: int

    estimated_cost: float