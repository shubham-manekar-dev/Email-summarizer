# app/api/v1/endpoints/health.py
from fastapi import APIRouter

router = APIRouter()


@router.get("/health", tags=["health"])
async def health() -> dict:
    """
    Simple health check endpoint.

    Returns:
        {"status": "ok"} if the service is running.
    """
    return {"status": "ok"}


