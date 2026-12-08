
from pydantic import BaseModel, Field
from uuid import UUID


class ChatRequest(BaseModel):
    message : str = Field(..., min_length=1, max_length=4000, description="Message sent by the user")
    conversation_id : UUID | None = Field(default=None, description="Existing conversation ID, if available")

class ChatResponse(BaseModel):
    conversation_id : UUID   
    user_message : str
    assistant_message : str
    
     