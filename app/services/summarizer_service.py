# app/services/summarizer_service.py
from typing import Literal
import textwrap

from app.models.requests import SummarizeEmailRequest
from app.models.responses import SummarizeEmailResponse
from app.providers.gemini_client import GeminiSummarizerClient
from app.core.config import settings

# ProviderType kept for future extension, but we always use Gemini now
ProviderType = Literal["AUTO", "OPENAI", "GEMINI"]


class SummarizerService:
    """
    Core business logic for summarizing emails.
    """

    def __init__(self) -> None:
        self._gemini_client: GeminiSummarizerClient | None = None

    def _get_gemini_client(self) -> GeminiSummarizerClient:
        if self._gemini_client is None:
            self._gemini_client = GeminiSummarizerClient()
        return self._gemini_client

    def _choose_provider(self, provider: ProviderType):
        """
        For now, always return Gemini.

        The `provider` arg is kept for API compatibility; later you could
        re-introduce OpenAI or other models here.
        """
        return self._get_gemini_client(), "GEMINI"

    def _build_prompt(self, req: SummarizeEmailRequest) -> str:
        """
        Build a robust prompt that:
        - Constrains sentence count.
        - Controls tone.
        - Focuses on purpose, decisions, and actions.
        """
        subject_part = f"Subject: {req.subject}\n" if req.subject else ""

        tone_map = {
            "neutral": "Use a neutral, professional tone.",
            "formal": "Use a formal business tone.",
            "casual": "Use a simple, friendly tone.",
        }
        tone_instruction = tone_map.get(req.tone.lower(), tone_map["neutral"])

        prompt = textwrap.dedent(
            f"""
            You are an assistant that summarizes long emails for busy professionals.

            {tone_instruction}
            - Summarize the email in {req.max_lines} short sentences.
            - Focus on: purpose of the email, key decisions, and required actions.
            - Ignore greetings, signatures, and small talk.
            - Do NOT invent any details that are not present in the email.
            - Output only the summary, no headings or bullet points.

            {subject_part}
            Email body:
            {req.body}
            """
        ).strip()

        return prompt

    async def summarize_email(
        self,
        req: SummarizeEmailRequest,
    ) -> SummarizeEmailResponse:
        """
        1) Build prompt
        2) Call Gemini
        3) Normalize result to requested max_lines
        """
        client, provider_name = self._choose_provider(req.provider)  # type: ignore[arg-type]
        prompt = self._build_prompt(req)

        max_tokens = 150  # reserved in case we want to enforce length later

        summary_text, used_tokens, model_name, latency_ms = await client.summarize(
            prompt=prompt,
            max_tokens=max_tokens,
        )

        lines = [ln.strip() for ln in summary_text.split("\n") if ln.strip()]
        if len(lines) > req.max_lines:
            lines = lines[: req.max_lines]

        final_summary = " ".join(lines)

        return SummarizeEmailResponse(
            summary=final_summary,
            provider=provider_name,
            model=model_name,
            used_tokens=used_tokens,
            latency_ms=latency_ms,
        )
