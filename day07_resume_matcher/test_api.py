
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Resume Matching API is running"


def test_valid_job_id():
    response = client.post("/match", json={"job_id": "J1"})
    assert response.status_code == 200


def test_invalid_job_id():
    response = client.post("/match", json={"job_id": "J99"})
    assert response.status_code == 404

def test_empty_job_id():
    response = client.post("/match", json={"job_id": ""})
    assert response.status_code == 422


def test_top_three_results_structure():
    response = client.post("/match", json={"job_id": "J1"})
    data = response.json()

    assert len(data["top_matches"]) == 3

    for match in data["top_matches"]:
        assert "resume_id" in match
        assert "similarity_score" in match
        assert "matched_keywords" in match