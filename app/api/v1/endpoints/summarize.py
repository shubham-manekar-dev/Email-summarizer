# app/api/v1/endpoints/summarize.py
from fastapi import APIRouter, HTTPException

from app.models.requests import SummarizeEmailRequest
from app.models.responses import SummarizeEmailResponse
from app.services.summarizer_service import SummarizerService

router = APIRouter()
service = SummarizerService()


@router.post(
    "/summarize-email",
    response_model=SummarizeEmailResponse,
    tags=["summarize"],
    summary="Summarize a long email into 2–3 lines.",
)
async def summarize_email(req: SummarizeEmailRequest) -> SummarizeEmailResponse:
    try:
        return await service.summarize_email(req)
    except ValueError as ve:
        raise HTTPException(status_code=500, detail=str(ve))
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to summarize email due to internal error.",
        )
