from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_check() -> None:
    """Test that the health endpoint returns the expected status and version."""
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "version": "0.1.0"}


def test_health_post_not_allowed() -> None:
    """Test that the health endpoint rejects POST requests."""
    response = client.post("/health")

    assert response.status_code == 405


def test_unknown_endpoint() -> None:
    """Test that an unknown endpoint returns HTTP 404."""
    response = client.get("/nonexistent")

    assert response.status_code == 404
