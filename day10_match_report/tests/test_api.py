from fastapi.testclient import TestClient

from day10_match_report.api import app


def test_match_report_success():
    with TestClient(app) as client:
        response = client.post(
            "/match-report",
            json={"job_id": "J1", "top_n": 5}
        )

    assert response.status_code == 200

    data = response.json()

    assert data["job_id"] == "J1"
    assert data["results_count"] == 5
    assert len(data["match_reports"]) == 5


def test_unknown_job_id():
    with TestClient(app) as client:
        response = client.post(
            "/match-report",
            json={"job_id": "J99", "top_n": 5}
        )

    assert response.status_code == 404


def test_invalid_number_of_results_zero():
    with TestClient(app) as client:
        response = client.post(
            "/match-report",
            json={"job_id": "J1", "top_n": 0}
        )

    assert response.status_code == 422


def test_invalid_number_of_results_above_limit():
    with TestClient(app) as client:
        response = client.post(
            "/match-report",
            json={"job_id": "J1", "top_n": 11}
        )

    assert response.status_code == 422


def test_correct_ranking_order():
    with TestClient(app) as client:
        response = client.post(
            "/match-report",
            json={"job_id": "J1", "top_n": 10}
        )

    reports = response.json()["match_reports"]

    scores = [
        report["combined_score"]
        for report in reports
    ]

    assert scores == sorted(scores, reverse=True)


def test_report_contains_explanation_and_skills():
    with TestClient(app) as client:
        response = client.post(
            "/match-report",
            json={"job_id": "J1", "top_n": 3}
        )

    report = response.json()["match_reports"][0]

    assert "hybrid_score" in report
    assert "skill_coverage" in report
    assert "matched_skills" in report
    assert "missing_skills" in report
    assert "reason" in report


def test_top_n_one_returns_one_result():
    with TestClient(app) as client:
        response = client.post(
            "/match-report",
            json={"job_id": "J1", "top_n": 1}
        )

    assert response.status_code == 200
    assert response.json()["results_count"] == 1