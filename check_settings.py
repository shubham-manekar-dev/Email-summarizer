# check_settings.py
from app.core.config import settings

print("DEFAULT_PROVIDER:", repr(settings.DEFAULT_PROVIDER))
print("OPENAI_MODEL:", repr(settings.OPENAI_MODEL))
print("GEMINI_MODEL:", repr(settings.GEMINI_MODEL))
