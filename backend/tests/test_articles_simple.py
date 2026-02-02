"""Tests for articles endpoints."""
import pytest
from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def test_get_articles_empty():
    """Test getting articles when empty."""
    response = client.get("/api/v1/articles/")
    # Should work even without articles
    assert response.status_code == 200
    data = response.json()
    assert "articles" in data
    assert "total" in data


def test_get_articles_by_category():
    """Test filtering articles by category."""
    response = client.get("/api/v1/articles/?category=health")
    assert response.status_code == 200
    data = response.json()
    assert "articles" in data


def test_get_featured_articles():
    """Test getting featured articles."""
    response = client.get("/api/v1/articles/featured")
    assert response.status_code == 200
    data = response.json()
    assert "articles" in data


def test_get_categories():
    """Test getting article categories."""
    response = client.get("/api/v1/articles/categories")
    assert response.status_code == 200
    data = response.json()
    assert "categories" in data


def test_search_articles():
    """Test article search."""
    response = client.get("/api/v1/articles/search?q=алкоголь")
    assert response.status_code == 200
    data = response.json()
    assert "articles" in data


def test_search_articles_short_query():
    """Test search validation - query too short."""
    response = client.get("/api/v1/articles/search?q=a")
    assert response.status_code == 422  # Validation error


def test_get_article_not_found():
    """Test getting non-existent article."""
    response = client.get("/api/v1/articles/nonexistent-id")
    # Should return 404 or handle gracefully
    assert response.status_code in [200, 404]


def test_mark_article_viewed():
    """Test marking article as viewed."""
    response = client.post("/api/v1/articles/some-id/view")
    # Should always succeed for privacy
    assert response.status_code == 200
    data = response.json()
    assert data.get("viewed") == True


def test_create_article_without_auth():
    """Test creating article without authentication."""
    article_data = {
        "title": "Test Article",
        "content": "Test content",
        "source": "Test Source"
    }
    response = client.post("/api/v1/articles/", json=article_data)
    # Should require authentication
    assert response.status_code in [401, 403]


def test_articles_pagination():
    """Test articles pagination."""
    response = client.get("/api/v1/articles/?page=1&page_size=10")
    assert response.status_code == 200
    data = response.json()
    assert "articles" in data
    assert "page" in data
    assert "page_size" in data


def test_featured_articles_limit():
    """Test featured articles limit parameter."""
    response = client.get("/api/v1/articles/featured?limit=10")
    assert response.status_code == 200


def test_invalid_page_size():
    """Test invalid page size validation."""
    response = client.get("/api/v1/articles/?page_size=1000")
    # Should fail validation (max 100)
    assert response.status_code == 422


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
