
from groq import AsyncGroq
from app.core.config import settings

def create_groq_client() -> AsyncGroq | None:
    if settings.GROQ_API_KEY is None:
        return None

    return AsyncGroq(
        api_key = settings.GROQ_API_KEY.get_secret_value()
    )

