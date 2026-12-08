
from uuid import uuid4
from fastapi import APIRouter, Depends
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import generate_response
from groq import AsyncGroq
from app.api.dependencies import get_groq_client

chat_router = APIRouter(
    prefix="/api/v1",
    tags=["Chat"]
)

@chat_router.post(
    "/chat",
    response_model= ChatResponse
)
async def chat(
    request: ChatRequest,
    groq_client: AsyncGroq = Depends(get_groq_client)
):
    conversation_id = request.conversation_id or uuid4()
    assistant_message = await generate_response(request.message, groq_client) 
    return ChatResponse(
        conversation_id=conversation_id,
        user_message=request.message,
        assistant_message=assistant_message
    )
