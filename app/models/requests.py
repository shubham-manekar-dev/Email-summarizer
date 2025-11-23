# app/models/requests.py
from pydantic import BaseModel, Field


class SummarizeEmailRequest(BaseModel):
    """
    Payload for summarizing an email.
    """

    subject: str | None = Field(
        default=None,
        description="Email subject (optional, but recommended).",
    )
    body: str = Field(
        ...,
        min_length=20,
        description="Raw email body text (plain text).",
    )
    max_lines: int = Field(
        3,
        ge=1,
        le=5,
        description="Maximum number of sentences in the summary (1–5).",
    )
    tone: str = Field(
        "neutral",
        description="Summary tone: neutral | formal | casual.",
    )
    provider: str = Field(
        "AUTO",
        description="LLM provider: AUTO | OPENAI | GEMINI.",
    )
