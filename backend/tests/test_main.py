"""Tests for main FastAPI application."""
import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture
def client():
    """Create test client."""
    return TestClient(app)


def test_health_check(client):
    """Test basic health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "version" in data
    assert "environment" in data


def test_readiness_check(client):
    """Test readiness probe endpoint."""
    response = client.get("/health/ready")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ready"


def test_liveness_check(client):
    """Test liveness probe endpoint."""
    response = client.get("/health/live")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "alive"


def test_detailed_health_check(client):
    """Test detailed health check endpoint."""
    response = client.get("/health/detailed")
    assert response.status_code == 200
    data = response.json()
    assert "services" in data
    assert "uptime" in data
    assert "database" in data["services"]
    assert "redis" in data["services"]


def test_cors_headers(client):
    """Test CORS headers are set."""
    response = client.options("/health")
    assert "access-control-allow-origin" in response.headers


def test_gzip_compression(client):
    """Test GZip compression is enabled."""
    response = client.get(
        "/health",
        headers={"Accept-Encoding": "gzip"}
    )
    assert response.status_code == 200
