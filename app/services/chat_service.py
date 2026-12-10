
from groq import AsyncGroq
from app.core.config import settings

async def generate_response(
        message:str,
        groq_client: AsyncGroq,

) -> str:
    response = await groq_client.chat.completions.create(
        model=settings.GROQ_MODEL,
        messages=[
            {
                "role": "user",
                "content": message,
            }
        ]
    )
    assistant_message = response.choices[0].message.content

    if not assistant_message or not assistant_message.strip():
        raise RuntimeError("Groq returned an empty response")

    return assistant_message

