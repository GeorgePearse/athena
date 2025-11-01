"""Tests for the API server."""

import pytest
from fastapi.testclient import TestClient
from api.server import app


@pytest.fixture
def client() -> TestClient:
    """Create a test client."""
    return TestClient(app)


def test_health_check(client: TestClient) -> None:
    """Test health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_list_models(client: TestClient) -> None:
    """Test listing models endpoint."""
    response = client.get("/models")
    assert response.status_code == 200
    assert "models" in response.json()
