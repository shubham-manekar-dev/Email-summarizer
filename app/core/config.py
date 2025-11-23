# app/core/config.py
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # OpenAI settings (unused now, but kept for future if needed)
    OPENAI_API_KEY: str | None = None
    OPENAI_MODEL: str = "gpt-4o-mini"

    # Gemini settings
    GEMINI_API_KEY: str | None = None
    GEMINI_MODEL: str = "gemini-2.5-flash"

    # Default provider – we’ll ignore this in code and always use Gemini,
    # but keeping for config completeness.
    DEFAULT_PROVIDER: str = "GEMINI"

    class Config:
        env_file = ".env"


settings = Settings()
