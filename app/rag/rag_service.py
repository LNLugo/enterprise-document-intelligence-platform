from time import perf_counter
from app.domain.answer_result import AnswerResult
from app.domain.source_reference import SourceReference
from app.llm.chat_service import ChatService
from app.llm.prompt_builder import PromptBuilder
from app.retrieval.retrieval_service import RetrievalService


class RAGService:
    """
    Orchestrates Retrieval-Augmented Generation.
    """

    def __init__(self):
        self.retrieval = RetrievalService()
        self.prompts = PromptBuilder()
        self.chat = ChatService()

    def ask(
        self,
        question: str,
        k: int = 5,
    ) -> AnswerResult:

        start = perf_counter()

        retrieval = self.retrieval.search(
            query=question,
            k=k,
        )

        messages = self.prompts.build(
            question,
            retrieval,
        )

        #
        # For now ChatService still returns a string.
        # We'll upgrade it in the next release.
        #
        answer = self.chat.chat(messages)

        latency = perf_counter() - start

        #
        # Convert retrieval SearchHits into domain objects.
        #
        sources = [
            SourceReference(
                document=hit.document.metadata.get("source", "Unknown"),
                page=hit.document.metadata.get("page", 0),
                score=hit.score,
            )
            for hit in retrieval.results
        ]

        return AnswerResult(
            question=question,
            answer=answer,
            sources=sources,
            latency_seconds=latency,
        )