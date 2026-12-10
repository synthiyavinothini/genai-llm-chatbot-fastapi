
import pytest
from pydantic import ValidationError
from uuid import UUID

from app.schemas.chat import ChatRequest, ChatResponse

#Positive testing
def test_chat_request_valid_message():
    request = ChatRequest(
        message="Hello, how are you?"
    )

    assert request.message == "Hello, how are you?"
    assert request.conversation_id is None


#Negative testing
def test_chat_request_missing_message():
    with pytest.raises(ValidationError) as exc_info:
        ChatRequest()

    errors = exc_info.value.errors()

    assert errors[0]["loc"] == ("message",)
    assert errors[0]["type"] == "missing"

def test_chat_request_empty_message():
    with pytest.raises(ValidationError):
        ChatRequest(message="")


def test_chat_request_invalid_uuid():
    with pytest.raises(ValidationError):
        ChatRequest(
            message="Hello",
            conversation_id="invalid-uuid"
        )


#Type validation
def test_chat_response_valid_data():
    response = ChatResponse(
        conversation_id=UUID("12345678-1234-5678-1234-567812345678"),
        user_message="Hello",
        assistant_message="Hello! How can I help you?"
    )

    assert response.user_message == "Hello"
    assert response.assistant_message == "Hello! How can I help you?"
    assert isinstance(response.conversation_id, UUID)


#Boundary testing
def test_chat_request_message_exceeds_max_length():
    long_message = "A" * 4001

    with pytest.raises(ValidationError):
        ChatRequest(message=long_message)
