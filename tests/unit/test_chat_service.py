

from unittest.mock import AsyncMock, MagicMock
from types import SimpleNamespace

import pytest
from app.core.config import settings
from app.services.chat_service import generate_response


@pytest.mark.anyio
async def test_generate_response_success():

    # Arrange: Create a simulated Groq response
    mock_response = SimpleNamespace(
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(
                    content="Hello! How can I help you?"
                )
            )
        ]
    )

    # Create a mock Groq client
    mock_groq_client = MagicMock()

    # Simulate the asynchronous Groq API call
    mock_groq_client.chat.completions.create = AsyncMock(
        return_value=mock_response
    )

    # Act: Call our service
    result = await generate_response(
        message="Hello",
        groq_client=mock_groq_client
    )

    # Assert: Verify the result
    assert result == "Hello! How can I help you?"

    # Verify that the Groq API method was called exactly once
    # mock_groq_client.chat.completions.create.assert_awaited_once()


    mock_groq_client.chat.completions.create.assert_awaited_once_with(
        model=settings.GROQ_MODEL,
        messages=[
            {"role": "user", "content": "Hello"}
        ]
    )



@pytest.mark.anyio
async def test_generate_response_when_content_is_none():

    # Arrange
    mock_response = SimpleNamespace(
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(content=None)
            )
        ]
    )

    mock_groq_client = MagicMock()
    mock_groq_client.chat.completions.create = AsyncMock(
        return_value=mock_response
    )

    # Act and Assert
    with pytest.raises(RuntimeError, match="Groq returned an empty response"):
        await generate_response(
            message="Hello",
            groq_client=mock_groq_client
        )

    mock_groq_client.chat.completions.create.assert_awaited_once()


@pytest.mark.anyio
async def test_generate_response_when_groq_api_fails():

    # Arrange
    mock_groq_client = MagicMock()

    mock_groq_client.chat.completions.create = AsyncMock(
        side_effect=RuntimeError("Groq API connection failed")
    )

    # Act and Assert
    with pytest.raises(
        RuntimeError,
        match="Groq API connection failed"
    ):
        await generate_response(
            message="Hello",
            groq_client=mock_groq_client
        )

    mock_groq_client.chat.completions.create.assert_awaited_once()



@pytest.mark.anyio
async def test_generate_response_when_groq_returns_empty_string():

    # Arrange
    mock_response = SimpleNamespace(
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(content="")
            )
        ]
    )

    mock_groq_client = MagicMock()
    mock_groq_client.chat.completions.create = AsyncMock(
        return_value=mock_response
    )

    # Act and Assert
    with pytest.raises(RuntimeError, match="Groq returned an empty response"):
        await generate_response(
            message="Hello",
            groq_client=mock_groq_client
        )

    mock_groq_client.chat.completions.create.assert_awaited_once()


@pytest.mark.anyio
async def test_generate_response_when_content_is_whitespace():

    mock_response = SimpleNamespace(
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(content="   ")
            )
        ]
    )

    mock_groq_client = MagicMock()
    mock_groq_client.chat.completions.create = AsyncMock(
        return_value=mock_response
    )

    with pytest.raises(RuntimeError, match="Groq returned an empty response"):
        await generate_response(
            message="Hello",
            groq_client=mock_groq_client
        )

        
    