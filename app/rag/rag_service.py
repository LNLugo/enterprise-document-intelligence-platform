from time import perf_counter

from app.domain.answer_result import AnswerResult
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

        answer = self.chat.chat(messages)

        latency = perf_counter() - start

        return AnswerResult(
            question=question,
            answer=answer,
            sources=retrieval.results,
            latency_seconds=latency,
        ) 