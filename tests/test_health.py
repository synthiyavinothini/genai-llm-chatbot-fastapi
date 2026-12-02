
from fastapi.testclient import TestClient
from app.core.config import settings
from app.main import app

client = TestClient(app)

def test_health_endpoint_returns_200():
    response = client.get("/api/v1/health")

    assert response.status_code == 200

def test_health_endpoint_returns_expected_data():
    response = client.get("/api/v1/health")
    data = response.json()
    assert data["status"] == "healthy"
    assert data["application"] == settings.APP_NAME
    assert data["version"] == settings.APP_VERSION


def test_health_endpoint_response_structure():
    response = client.get("/api/v1/health")

    data = response.json()

    assert set(data.keys()) == {"status", "application", "version"}

