# app/models/responses.py
from pydantic import BaseModel


class SummarizeEmailResponse(BaseModel):
    """
    Response returned by the summarization endpoint.
    """

    summary: str
    provider: str
    model: str | None = None
    used_tokens: int | None = None
    latency_ms: int | None = None
