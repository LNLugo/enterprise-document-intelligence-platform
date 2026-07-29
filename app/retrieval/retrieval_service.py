from time import perf_counter

from app.domain.retrieval_result import RetrievalResult, SearchHit
from app.retrieval.vector_store import VectorStore


class RetrievalService:

    def __init__(self):
        self.vector_store = VectorStore()

    def search(
        self,
        query: str,
        k: int = 5,
    ) -> RetrievalResult:

        start = perf_counter()

        matches = self.vector_store.similarity_search(query, k * 3)

        seen = set()
        results = []

        for document, score in matches:

            # Deduplicate by source + page
            key = (
                document.metadata.get("source"),
                document.metadata.get("page"),
            )

            if key in seen:
                continue

            seen.add(key)

            results.append(
                SearchHit(
                    document=document,
                    score=score,
                )
            )

            if len(results) == k:
                break

        latency = perf_counter() - start

        return RetrievalResult(
            query=query,
            results=results,
            total_results=len(results),
            latency_seconds=latency,
        )