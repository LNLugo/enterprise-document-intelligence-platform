from openai import OpenAI

from app.config.settings import settings


class ChatService:
    """
    Handles communication with the language model.
    """

    def __init__(self):
        self.client = OpenAI(api_key=settings.openai_api_key)

    def chat(self, messages: list[dict]) -> str:
        """
        Send messages to the configured chat model.
        """

        response = self.client.chat.completions.create(
            model=settings.chat_model,
            messages=messages,
        )

        return response.choices[0].message.content.strip()