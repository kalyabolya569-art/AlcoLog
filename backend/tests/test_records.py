"""Tests for records endpoints."""
import pytest
from fastapi.testclient import TestClient
from datetime import datetime, timedelta
from app.main import app


@pytest.fixture
def client():
    """Create test client."""
    return TestClient(app)


@pytest.fixture
def auth_headers(client):
    """Get authentication headers for testing."""
    # First, register a test user
    user_data = {
        "email": "test_records@example.com",
        "password": "TestPassword123"
    }
    response = client.post("/api/v1/auth/register", json=user_data)
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_create_record(client, auth_headers):
    """Test creating a new record."""
    record_data = {
        "date": datetime.now().isoformat(),
        "consumed": False,
        "notes": "Feeling great!",
        "mood": "excellent",
        "energy_level": 9
    }
    response = client.post("/api/v1/records/", json=record_data, headers=auth_headers)
    assert response.status_code in [200, 201, 409]  # 409 if duplicate


def test_get_records_empty(client, auth_headers):
    """Test getting records when empty."""
    response = client.get("/api/v1/records/", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert "records" in data
    assert "total" in data


def test_get_today_record(client, auth_headers):
    """Test getting today's record."""
    response = client.get("/api/v1/records/today", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert "is_recorded" in data
    assert "date" in data


def test_get_records_summary(client, auth_headers):
    """Test getting records summary."""
    response = client.get("/api/v1/records/stats/summary", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert "total_records" in data
    assert "current_streak" in data
    assert "sober_percentage" in data


def test_unauthorized_create_record(client):
    """Test creating record without authentication."""
    record_data = {
        "date": datetime.now().isoformat(),
        "consumed": False
    }
    response = client.post("/api/v1/records/", json=record_data)
    assert response.status_code in [401, 403]  # Unauthorized


def test_invalid_date_validation(client, auth_headers):
    """Test date validation (can't be in future)."""
    future_date = datetime.now() + timedelta(days=1)
    record_data = {
        "date": future_date.isoformat(),
        "consumed": False
    }
    response = client.post("/api/v1/records/", json=record_data, headers=auth_headers)
    assert response.status_code == 422  # Validation error


def test_invalid_energy_level(client, auth_headers):
    """Test energy level validation (must be 1-10)."""
    record_data = {
        "date": datetime.now().isoformat(),
        "consumed": False,
        "energy_level": 15  # Invalid
    }
    response = client.post("/api/v1/records/", json=record_data, headers=auth_headers)
    assert response.status_code == 422  # Validation error


def test_records_pagination(client, auth_headers):
    """Test records pagination."""
    response = client.get(
        "/api/v1/records/?limit=10&offset=0",
        headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert "records" in data
