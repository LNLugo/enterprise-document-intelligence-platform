from app.domain.retrieval_result import RetrievalResult


class PromptBuilder:
    """
    Builds a grounded prompt using retrieved context.
    """

    SYSTEM_PROMPT = """You are EDIP, an Enterprise Document Intelligence assistant.

Answer ONLY using the supplied context.

If the answer cannot be found in the context, reply:

'I cannot find that information in the indexed documents.'

Do not invent information.
Always be factual.
"""

    def build(
        self,
        question: str,
        retrieval: RetrievalResult,
    ) -> list[dict]:

        context = []

        for hit in retrieval.results:

            source = hit.document.metadata.get("source", "Unknown")
            page = hit.document.metadata.get("page", "Unknown")

            context.append(
                f"""
Source: {source}
Page: {page}

{hit.document.page_content}
"""
            )

        user_prompt = f"""
Question

{question}


Context

{"-" * 60}

{chr(10).join(context)}
"""

        return [
            {
                "role": "system",
                "content": self.SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": user_prompt,
            },
        ]