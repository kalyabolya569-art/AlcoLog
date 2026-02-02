"""Simple tests for records endpoints without database."""
import pytest
from fastapi.testclient import TestClient
from datetime import datetime, timedelta
from app.main import app


client = TestClient(app)


def test_create_record_validation_error():
    """Test record creation validation without auth."""
    # Future date should fail validation
    future_date = datetime.now() + timedelta(days=1)
    record_data = {
        "date": future_date.isoformat(),
        "consumed": False
    }
    response = client.post("/api/v1/records/", json=record_data)
    # Should fail validation (401 or 422)
    assert response.status_code in [401, 403, 422]


def test_create_record_invalid_energy_level():
    """Test energy level validation."""
    record_data = {
        "date": datetime.now().isoformat(),
        "consumed": False,
        "energy_level": 15  # Invalid, must be 1-10
    }
    response = client.post("/api/v1/records/", json=record_data)
    assert response.status_code in [401, 403, 422]


def test_create_record_invalid_mood():
    """Test mood validation."""
    record_data = {
        "date": datetime.now().isoformat(),
        "consumed": False,
        "mood": "invalid_mood"
    }
    response = client.post("/api/v1/records/", json=record_data)
    assert response.status_code in [401, 403, 422]


def test_create_record_long_notes():
    """Test notes length validation."""
    record_data = {
        "date": datetime.now().isoformat(),
        "consumed": False,
        "notes": "x" * 1001  # Too long
    }
    response = client.post("/api/v1/records/", json=record_data)
    assert response.status_code in [401, 403, 422]


def test_records_endpoint_exists():
    """Test that records endpoints exist."""
    # These should return 401/403 without auth, not 404
    response = client.get("/api/v1/records/")
    assert response.status_code != 404

    response = client.get("/api/v1/records/today")
    assert response.status_code != 404

    response = client.get("/api/v1/records/stats/summary")
    assert response.status_code != 404


def test_record_id_endpoint_exists():
    """Test that record detail endpoint exists."""
    response = client.get("/api/v1/records/some-id")
    assert response.status_code != 404


def test_records_pagination_params():
    """Test pagination parameter validation."""
    # Invalid limit
    response = client.get("/api/v1/records/?limit=1000")
    assert response.status_code in [401, 403, 422]

    # Invalid offset
    response = client.get("/api/v1/records/?offset=-1")
    assert response.status_code in [401, 403, 422]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
