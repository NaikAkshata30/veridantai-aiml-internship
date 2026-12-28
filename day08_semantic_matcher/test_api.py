
import pytest
from fastapi.testclient import TestClient

from main import app


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_home_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Resume Matching API is running"


def test_match_tfidf(client):
    response = client.post(
        "/match",
        json={"job_id": "J1", "method": "tfidf"}
    )

    assert response.status_code == 200

    data = response.json()
    assert data["method"] == "tfidf"
    assert len(data["top_matches"]) == 3
    assert "resume_id" in data["top_matches"][0]
    assert "similarity_score" in data["top_matches"][0]


def test_match_embedding(client):
    response = client.post(
        "/match",
        json={"job_id": "J1", "method": "embedding"}
    )

    assert response.status_code == 200

    data = response.json()
    assert data["method"] == "embedding"
    assert len(data["top_matches"]) == 3
    assert "similarity_score" in data["top_matches"][0]


def test_match_hybrid(client):
    response = client.post(
        "/match",
        json={"job_id": "J2", "method": "hybrid", "alpha": 0.3}
    )

    assert response.status_code == 200

    data = response.json()
    assert data["method"] == "hybrid"
    assert data["alpha"] == 0.3
    assert len(data["top_matches"]) == 3


def test_invalid_method_returns_422(client):
    response = client.post(
        "/match",
        json={"job_id": "J1", "method": "bm25"}
    )

    assert response.status_code == 422


def test_invalid_job_id_returns_404(client):
    response = client.post(
        "/match",
        json={"job_id": "J99", "method": "hybrid"}
    )

    assert response.status_code == 404


def test_invalid_alpha_returns_422(client):
    response = client.post(
        "/match",
        json={"job_id": "J1", "method": "hybrid", "alpha": 1.5}
    )

    assert response.status_code == 422
