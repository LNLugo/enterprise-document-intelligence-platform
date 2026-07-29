import json
import time
from pathlib import Path

from app.evaluation.models import (
    EvaluationQuestion,
    EvaluationResult,
    EvaluationSummary,
)
from app.rag.rag_service import RAGService


class Evaluator:
    """
    Runs an evaluation dataset against the RAG system.
    """

    def __init__(self):
        self.rag = RAGService()

    def run(self, dataset: str):

        dataset_path = Path(dataset)

        with open(dataset_path, "r", encoding="utf-8") as f:
            raw_questions = json.load(f)

        questions = [
            EvaluationQuestion(**item)
            for item in raw_questions
        ]

        results = []

        for q in questions:

            start = time.perf_counter()

            response = self.rag.ask(q.question)

            latency = time.perf_counter() - start

            answer = response.answer.lower()

            matches = sum(
                1
                for keyword in q.expected_keywords
                if keyword.lower() in answer
            )

            score = matches / len(q.expected_keywords)

            results.append(
                EvaluationResult(
                    question=q.question,
                    answer=response.answer,
                    keyword_score=score,
                    latency_seconds=latency,
                    sources=len(response.sources),
                    passed=score >= 0.80,
                )
            )

        summary = EvaluationSummary(
            dataset=dataset_path,
            total_questions=len(results),
            passed=sum(r.passed for r in results),
            average_keyword_score=sum(r.keyword_score for r in results)
            / len(results),
            average_latency=sum(r.latency_seconds for r in results)
            / len(results),
        )

        return summary, results