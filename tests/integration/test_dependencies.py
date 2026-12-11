
from unittest.mock import MagicMock

import pytest
from fastapi import HTTPException, status

from app.api.dependencies import get_groq_client


def create_mock_request(groq_client):
    mock_request = MagicMock()
    mock_request.app.state.groq_client = groq_client
    return mock_request


def test_get_groq_client_returns_existing_client():

    # Arrange
    mock_groq_client = MagicMock()
    mock_request = create_mock_request(mock_groq_client)

    # Act
    result = get_groq_client(mock_request)

    # Assert
    assert result is mock_groq_client


def test_get_groq_client_when_client_is_not_configured():

    # Arrange
    mock_request = create_mock_request(None)

    # Act and Assert
    with pytest.raises(HTTPException) as exc_info:
        get_groq_client(mock_request)

    assert exc_info.value.status_code == status.HTTP_503_SERVICE_UNAVAILABLE
    assert exc_info.value.detail == "Groq Client is not configured"


def test_get_groq_client_returns_same_instance_on_repeated_calls():

    # Arrange
    mock_groq_client = MagicMock()
    mock_request = create_mock_request(mock_groq_client)

    # Act
    first_client = get_groq_client(mock_request)
    second_client = get_groq_client(mock_request)

    # Assert
    assert first_client is second_client

    