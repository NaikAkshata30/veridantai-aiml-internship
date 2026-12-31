# Day 10 – Explainable Resume Match Report

## 1. Project Overview

An explainable resume matching system that combines:

- Day 8: Semantic Hybrid Matching
- Day 9: Skill Coverage Analysis

It generates ranked resume match reports for a selected job description. The system supports human review and does not make hiring decisions.

## 2. Combined Scoring

**Formula:**

Combined Score = α × Day 8 Hybrid Score + (1 − α) × Day 9 Skill Coverage

Both scores are normalized to the range 0–1.

The Day 8 hybrid score combines TF-IDF and sentence-transformer similarity using an internal weight of 0.5.

## 3. Weight Selection

Weights were tested using training jobs J1, J2 and J3.

| Combined Weight | Training Precision@3 |
|---|---:|
| 0.25 | 0.667 |
| 0.50 | 0.667 |
| **0.75** | **0.778** |

**Selected combined weight: 0.75**

## 4. Held-Out Comparison

The selected weight was evaluated on J4 and J5.

| Method | J4 | J5 | Average Precision@3 |
|---|---:|---:|---:|
| Day 8 Hybrid | 1.000 | 0.667 | 0.833 |
| Day 9 Skill Coverage | 1.000 | 0.667 | 0.833 |
| Combined (0.75) | 1.000 | 0.667 | 0.833 |

### Conclusion

Combined scoring matched the performance of both baselines but did not outperform them on the held-out jobs.

## 5. FastAPI Endpoint

**POST `/match-report`**

Accepts:
- `job_id`: Job identifier.
- `top_n`: Number of results, from 1 to 10.

Example request:

```json
{
  "job_id": "J1",
  "top_n": 5
}
```

Each match report contains:
- Combined score
- Day 8 hybrid score
- Day 9 skill coverage
- Matched skills
- Missing skills
- Short plain-English explanation

The API handles unknown job IDs with HTTP 404 and invalid result counts with HTTP 422.

Swagger documentation: `http://127.0.0.1:8000/docs`

### Example API result

**Job:** Python Backend Engineer

**Resume:** R1

| Field | Result |
|---|---|
| Combined score | 0.8485 |
| Hybrid score | 0.8313 |
| Skill coverage | 90% |
| Matched skills | 9 of 10 |
| Missing skill | pytest |

**Explanation:** Matches 9 of 10 required skills, with additional semantic similarity.

## 6. Streamlit Demo

The Streamlit interface allows users to:

1. Select a job description.
2. Choose between 1 and 10 match reports.
3. Generate ranked resume match reports.
4. View combined scores, both component scores, matched skills, missing skills and explanations.

The application displays results in descending combined-score order.

## 7. Limitations

1. The dataset contains only five synthetic jobs, with two held-out jobs. The evaluation may not generalize to real-world recruitment data.
2. Dictionary-based skill extraction may miss unfamiliar skill names, aliases or alternative wording.
3. Semantic similarity can identify related content even when a resume does not explicitly demonstrate a required skill.

A high semantic score with low skill coverage may occur because related concepts appear in the resume without all required skills being present.

## Screenshots

### 1. Swagger API Response
![Swagger Match Report](screenshots/swagger_match_report.png)

### 2. Streamlit Demo
![Streamlit Demo](screenshots/streamlit_demo.png)

### 3. Pytest Results
![Pytest Results](screenshots/pytest_results.png)

## 9. Running the Project

### Run FastAPI

```bash
python -m uvicorn day10_match_report.api:app --reload
```

### Run Streamlit

```bash
python -m streamlit run day10_match_report/streamlit_app.py
```

### Run Evaluation

```bash
python -m day10_match_report.evaluation
```

### Run Tests

```bash
python -m pytest -v day10_match_report/tests
```

**Test result:** 7 passed.

## 10. Ethical Consideration

All project data is synthetic. The match reports provide decision-support information only. Final evaluation must be performed by a human. The system does not make hiring or rejection decisions.