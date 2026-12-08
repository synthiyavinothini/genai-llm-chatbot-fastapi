
from fastapi import Request, status, HTTPException
from groq import AsyncGroq


def get_groq_client(request: Request) -> AsyncGroq:
    groq_client = request.app.state.groq_client

    if groq_client is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Groq Client is not configured"
        )
    
    return groq_client
