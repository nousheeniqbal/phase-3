"""Integration tests for the API."""
import pytest
from fastapi.testclient import TestClient
from src.main import create_app


@pytest.fixture
def client():
    app = create_app()
    with TestClient(app) as test_client:
        yield test_client


def test_read_root(client):
    """Test the root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()
    assert response.json()["message"] == "Welcome to the Todo API"


def test_health_check(client):
    """Test the health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert "status" in response.json()
    assert response.json()["status"] == "healthy"


def test_auth_endpoints_exist(client):
    """Test that auth endpoints are registered."""
    # Test that we get proper error for missing data rather than 404
    response = client.post("/auth/register")
    # Should get validation error, not 404, meaning endpoint exists
    assert response.status_code in [422, 400]  # validation error or bad request


def test_tasks_endpoints_exist(client):
    """Test that tasks endpoints are registered."""
    # Test that we get proper error for missing auth rather than 404
    response = client.get("/tasks/")
    # Should get auth error, not 404, meaning endpoint exists
    assert response.status_code in [401, 403]  # unauthenticated or forbidden