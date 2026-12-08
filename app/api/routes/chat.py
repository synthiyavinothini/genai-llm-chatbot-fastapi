
from uuid import uuid4
from fastapi import APIRouter
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import generated_response

chat_router = APIRouter(
    prefix="/api/v1",
    tags=["CHAT"]
)

@chat_router.post(
    "/chat",
    response_model= ChatResponse
)
def chat(request: ChatRequest):
    conversation_id = request.conversation_id or uuid4()
    assistant_message = generated_response(request.message) 
    return ChatResponse(
        conversation_id=conversation_id,
        user_message=request.message,
        assistant_message=assistant_message
    )
