# app/providers/openai_client.py
import time
from typing import Tuple

from openai import OpenAI
from app.providers.base import BaseSummarizerClient
from app.core.config import settings


class OpenAISummarizerClient(BaseSummarizerClient):
    """
    OpenAI-based summarizer using the Responses API.
    """

    def __init__(self) -> None:
        if not settings.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is not set in environment/.env")

        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = settings.OPENAI_MODEL

    async def summarize(
        self,
        prompt: str,
        max_tokens: int,
    ) -> Tuple[str, int, str, int]:
        start = time.time()

        response = self.client.responses.create(
            model=self.model,
            input=prompt,
            max_output_tokens=max_tokens,
            temperature=0.3,
        )

        summary_text: str = response.output_text.strip()
        used_tokens = getattr(response.usage, "total_tokens", None) or 0
        latency_ms = int((time.time() - start) * 1000)

        return summary_text, used_tokens, self.model, latency_ms
