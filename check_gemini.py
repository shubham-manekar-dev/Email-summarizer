from google import genai
from app.core.config import settings

print("Gemini key exists:", bool(settings.GEMINI_API_KEY))

client = genai.Client(api_key=settings.GEMINI_API_KEY)

resp = client.models.generate_content(
    model=settings.GEMINI_MODEL,
    contents="Summarize this in 1 line: I am testing the Smart Email Shortener."
)

print("Response:", resp.text)
