# app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.endpoints import health, summarize


def create_app() -> FastAPI:
    app = FastAPI(
        title="Smart Email Shortener API",
        version="1.0.0",
        description="Summarizes long emails into 2–3 lines using Gemini.",
    )

    # Simple CORS for local/static HTML use
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(health.router, prefix="")
    app.include_router(summarize.router, prefix="/v1")

    return app


app = create_app()
