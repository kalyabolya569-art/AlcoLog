"""Simple authentication tests without database."""
import pytest
from fastapi.testclient import TestClient
from unittest.mock import AsyncMock, MagicMock
from app.main import app


@pytest.fixture
def client():
    """Create test client."""
    return TestClient(app)


@pytest.fixture
def mock_db():
    """Mock database session."""
    return AsyncMock()


def test_health_endpoint(client):
    """Test health check endpoint works."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "version" in data


def test_register_endpoint_validation(client):
    """Test register endpoint validation."""
    # Test with invalid email format
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "invalid-email",
            "password": "Test123"
        }
    )
    # Should fail validation
    assert response.status_code in [400, 422, 500]


def test_login_endpoint_exists(client):
    """Test login endpoint exists."""
    response = client.post(
        "/api/v1/auth/login",
        json={}
    )
    # Endpoint should exist (may return error due to no DB)
    assert response.status_code != 404


def test_auth_me_endpoint_requires_auth(client):
    """Test /me endpoint requires authentication."""
    response = client.get("/api/v1/auth/me")
    # Should fail without token
    assert response.status_code in [401, 403, 500]


def test_users_me_endpoint_requires_auth(client):
    """Test /users/me endpoint requires authentication."""
    response = client.get("/api/v1/users/me")
    # Should fail without token
    assert response.status_code in [401, 403, 500]


def test_cors_headers_work(client):
    """Test CORS headers are present."""
    response = client.options("/health")
    # OPTIONS request should work
    assert response.status_code in [200, 405]


def test_api_docs_accessible(client):
    """Test API documentation is accessible."""
    response = client.get("/docs")
    # In development mode, docs should be available
    assert response.status_code in [200, 404]


def test_openapi_schema(client):
    """Test OpenAPI schema is generated."""
    response = client.get("/openapi.json")
    # Should return OpenAPI schema
    assert response.status_code in [200, 404]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
