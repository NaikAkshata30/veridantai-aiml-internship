from fastapi.testclient import TestClient

from day09_skill_gap.api import app


client = TestClient(app)


def test_successful_skill_gap():
    response = client.post(
        "/skill-gap",
        json={"job_id": "J1", "resume_id": "R1"}
    )

    assert response.status_code == 200
    data = response.json()

    assert data["job_id"] == "J1"
    assert data["resume_id"] == "R1"
    assert data["coverage_percentage"] == 90.0
    assert "pytest" in data["missing_skills"]


def test_unknown_job_id():
    response = client.post(
        "/skill-gap",
        json={"job_id": "J99", "resume_id": "R1"}
    )

    assert response.status_code == 404


def test_unknown_resume_id():
    response = client.post(
        "/skill-gap",
        json={"job_id": "J1", "resume_id": "R99"}
    )

    assert response.status_code == 404


def test_resume_with_no_matching_skills():
    response = client.post(
        "/skill-gap",
        json={"job_id": "J1", "resume_id": "R19"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["matched_skills"] == []
    assert data["coverage_percentage"] == 0.0
    assert len(data["missing_skills"]) > 0


def test_missing_job_id():
    response = client.post(
        "/skill-gap",
        json={"resume_id": "R1"}
    )

    assert response.status_code == 422


def test_missing_resume_id():
    response = client.post(
        "/skill-gap",
        json={"job_id": "J1"}
    )

    assert response.status_code == 422