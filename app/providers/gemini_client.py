# app/providers/gemini_client.py
import time
from typing import Tuple

from google import genai

from app.providers.base import BaseSummarizerClient
from app.core.config import settings


class GeminiSummarizerClient(BaseSummarizerClient):
    """
    Google Gemini-based summarizer.
    """

    def __init__(self) -> None:
        if not settings.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY is not set in environment/.env")

        # Create the Gemini client
        self.client = genai.Client(api_key=settings.GEMINI_API_KEY)
        self.model = settings.GEMINI_MODEL

    async def summarize(
        self,
        prompt: str,
        max_tokens: int,
    ) -> Tuple[str, int, str, int]:
        start = time.time()

        # Generate content using Gemini
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
        )

        # `response.text` contains the plain text output
        summary_text = (response.text or "").strip()
        used_tokens = 0  # google-genai SDK doesn’t expose token counts in all modes yet
        latency_ms = int((time.time() - start) * 1000)

        return summary_text, used_tokens, self.model, latency_ms
