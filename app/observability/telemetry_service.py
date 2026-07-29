 from datetime import datetime
from uuid import uuid4

from app.config.settings import settings
from app.observability.cost_estimator import CostEstimator
from app.observability.rag_trace import RAGTrace


class TelemetryService:
    """
    Builds telemetry information for each RAG request.
    """

    def __init__(self):
        self.cost_estimator = CostEstimator()

    def build_trace(
        self,
        *,
        question: str,
        retrieval_latency: float,
        generation_latency: float,
        retrieved_chunks: int,
        unique_documents: int,
        prompt_tokens: int,
        completion_tokens: int,
    ) -> RAGTrace:

        total_latency = retrieval_latency + generation_latency

        return RAGTrace(
            trace_id=str(uuid4()),
            timestamp=datetime.utcnow(),

            question=question,

            model=settings.chat_model,
            embedding_model=settings.embedding_model,

            retrieval_latency=retrieval_latency,
            generation_latency=generation_latency,
            total_latency=total_latency,

            retrieved_chunks=retrieved_chunks,
            unique_documents=unique_documents,

            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=prompt_tokens + completion_tokens,

            estimated_cost=self.cost_estimator.estimate(
                prompt_tokens,
                completion_tokens,
            ),
        )