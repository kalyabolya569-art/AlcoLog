"""Tests for authentication endpoints."""
import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture
def client():
    """Create test client."""
    return TestClient(app)


@pytest.fixture
def test_user_data():
    """Test user data."""
    return {
        "email": "test@example.com",
        "password": "TestPassword123"
    }


def test_register_user(client, test_user_data):
    """Test user registration."""
    response = client.post("/api/v1/auth/register", json=test_user_data)
    assert response.status_code == 200
    data = response.json()
    assert "user" in data
    assert "access_token" in data
    assert "refresh_token" in data
    assert data["user"]["email"] == test_user_data["email"]
    assert data["user"]["isAnonymous"] == False


def test_register_duplicate_email(client, test_user_data):
    """Test registration with duplicate email."""
    # First registration
    client.post("/api/v1/auth/register", json=test_user_data)

    # Second registration with same email
    response = client.post("/api/v1/auth/register", json=test_user_data)
    assert response.status_code == 409  # Conflict


def test_login_with_email(client, test_user_data):
    """Test login with email and password."""
    # Register user first
    client.post("/api/v1/auth/register", json=test_user_data)

    # Login
    login_data = {
        "email": test_user_data["email"],
        "password": test_user_data["password"]
    }
    response = client.post("/api/v1/auth/login", json=login_data)
    assert response.status_code == 200
    data = response.json()
    assert "user" in data
    assert "access_token" in data
    assert data["user"]["email"] == test_user_data["email"]


def test_login_invalid_credentials(client):
    """Test login with invalid credentials."""
    login_data = {
        "email": "nonexistent@example.com",
        "password": "WrongPassword123"
    }
    response = client.post("/api/v1/auth/login", json=login_data)
    assert response.status_code == 401


def test_get_current_user(client, test_user_data):
    """Test getting current user info."""
    # Register and login
    register_response = client.post("/api/v1/auth/register", json=test_user_data)
    token = register_response.json()["access_token"]

    # Get current user
    headers = {"Authorization": f"Bearer {token}"}
    response = client.get("/api/v1/users/me", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == test_user_data["email"]


def test_get_current_user_without_token(client):
    """Test getting current user without token."""
    response = client.get("/api/v1/users/me")
    assert response.status_code == 403  # Forbidden


def test_update_user_preferences(client, test_user_data):
    """Test updating user preferences."""
    # Register and login
    register_response = client.post("/api/v1/auth/register", json=test_user_data)
    token = register_response.json()["access_token"]

    # Update preferences
    update_data = {
        "preferences": {
            "timezone": "Europe/Moscow",
            "notification_time": "08:00",
            "language": "ru",
            "daily_reminder_enabled": False
        }
    }
    headers = {"Authorization": f"Bearer {token}"}
    response = client.put("/api/v1/users/me", json=update_data, headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["preferences"]["timezone"] == "Europe/Moscow"
    assert data["preferences"]["notification_time"] == "08:00"
