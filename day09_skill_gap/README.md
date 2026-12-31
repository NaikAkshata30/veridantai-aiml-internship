# Day 9 – Skill Extraction & Skill-Gap Analysis

**An automated skill extraction and comparison system that identifies the skills a resume has, the skills a job requires, and the gaps between them.**

## Overview

Skill extraction is an important part of resume analysis. A resume may contain several technical skills, while a job description specifies a different set of requirements.

This project develops a **dictionary-based Skill Extraction and Skill-Gap Analysis System** using Python and Regular Expressions.

It extracts technical skills from synthetic resumes and job descriptions, compares the extracted skill sets, and generates a report containing:

- Required skills
- Matched skills
- Missing skills
- Required skill coverage percentage

The project also exposes a REST API using FastAPI, allowing users to request skill-gap reports by providing a resume ID and a job ID.

**Note:** This system supports skill comparison and human review. It does not make hiring or rejection recommendations.

## Key Features

- Skill dictionary containing 79 canonical skills with aliases.
- Extraction of skills from 20 synthetic resumes and 5 job descriptions.
- Context-aware handling of C, C++, C#, R and Go.
- Detection of Go in phrases such as "Experienced in Go" and R in skill lists such as "Python, R and SQL".
- Identification of matched and missing technical skills.
- Calculation of required skill coverage.
- Manual evaluation using 10 labelled resumes.
- Precision and recall evaluation.
- FastAPI endpoint for skill-gap analysis.
- Automated API and skill-extraction testing using Pytest.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| Regular Expressions | Skill extraction |
| JSON | Dataset and skill dictionary storage |
| FastAPI | REST API development |
| Pydantic | Request validation |
| Pytest | Automated testing |
| Uvicorn | API server |

## Project Structure

```text
day09_skill_gap/
│
├── data/
│   ├── skills.json
│   ├── resumes.json
│   ├── jobs.json
│   └── manual_labels.json
│
├── tests/
│   ├── test_api.py
│   └── test_skill_extractor.py
│
├── screenshots/
│   ├── swagger_api_overview.png
│   ├── skill_gap_api_success.png
│   ├── unknown_job_404.png
│   ├── unknown_resume_404.png
│   ├── no_matching_skills_200.png
│   └── pytest_results.png
│
├── skill_extractor.py
├── skill_gap.py
├── evaluation.py
├── evaluation.md
├── api.py
└── README.md
```

## How It Works

The system follows a sequence of five steps:

1. **Load Data:** Load the skill dictionary, resume dataset and job-description dataset.
2. **Extract Skills:** Identify canonical skills using predefined aliases and regular-expression patterns.
3. **Compare Skills:** Compare the extracted resume skills with the required job skills.
4. **Identify Skill Gaps:** Separate matched skills from missing skills.
5. **Calculate Coverage:** Calculate the percentage of required skills covered by the resume.

### Skill-Gap Calculation

The coverage percentage is calculated as:

\[
\text{Coverage} =
\frac{\text{Matched Required Skills}}
{\text{Total Required Skills}}\times 100
\]

For example, if a job requires 10 skills and a resume contains 9 of them:

\[
\text{Coverage} = \frac{9}{10}\times100=90\%
\]

## API Documentation

The project uses FastAPI to expose the skill-gap analysis functionality.

### Starting the API

```bash
uvicorn day09_skill_gap.api:app --reload
```

Once the server starts, open the interactive Swagger documentation:

`http://127.0.0.1:8000/docs`

### Endpoint

**POST `/skill-gap`**

Accepts a job ID and resume ID and returns a skill-gap report.

### Example Request

```json
{
  "job_id": "J1",
  "resume_id": "R1"
}
```

### Example Successful Response

**Status Code: 200 OK**

```json
{
  "job_id": "J1",
  "job_title": "Python Backend Engineer",
  "resume_id": "R1",
  "required_skills": [
    "Django",
    "Docker",
    "FastAPI",
    "Microservices",
    "PostgreSQL",
    "Python",
    "REST API",
    "Redis",
    "SQL",
    "pytest"
  ],
  "matched_skills": [
    "Django",
    "Docker",
    "FastAPI",
    "Microservices",
    "PostgreSQL",
    "Python",
    "REST API",
    "Redis",
    "SQL"
  ],
  "missing_skills": [
    "pytest"
  ],
  "coverage_percentage": 90.0
}
```

**Interpretation:** Resume R1 contains 9 out of the 10 required skills for the Python Backend Engineer position. The missing skill is `pytest`, resulting in 90% skill coverage.

### Error Handling

The API also handles invalid identifiers.

| Scenario | Status Code | Response |
|---|---:|---|
| Unknown job ID | 404 | Job ID not found |
| Unknown resume ID | 404 | Resume ID not found |
| Missing request field | 422 | Validation Error |

A resume with no matching skills is still a valid request. The API returns HTTP 200 with an empty matched-skills list and 0% coverage.

## Evaluation

To evaluate the skill extractor, 10 resumes were manually labelled by reviewing their resume text.

The extracted skills were compared with these manual labels.

### Evaluation Metrics

**1. True Positive (TP)**

A skill that was present in the manual labels and correctly extracted by the system.

**2. False Positive (FP)**

A skill extracted by the system but not present in the manual labels.

**3. False Negative (FN)**

A skill present in the manual labels but missed by the extractor.

**4. Precision**

Precision measures how many of the extracted skills were correct.

\[
\text{Precision} = \frac{TP}{TP+FP}
\]

**5. Recall**

Recall measures how many of the manually labelled skills were successfully identified.

\[
\text{Recall} = \frac{TP}{TP+FN}
\]

### Evaluation Results

| Metric | Result |
|---|---:|
| Manually labelled resumes | 10 |
| True Positives | 82 |
| False Positives | 0 |
| False Negatives | 0 |
| Precision | 100% |
| Recall | 100% |

**Interpretation:**

- 100% precision means all 82 extracted skill instances matched the manual labels.
- 100% recall means the extractor identified all 82 manually labelled skill instances.
- No false positives or false negatives were observed in this evaluation sample.

**Evaluation limitation:** The skill dictionary and aliases were refined using the same synthetic resumes used for evaluation. Therefore, these results may overestimate performance on unseen resumes. An independent test dataset is needed to assess generalization.

See [`evaluation.md`](evaluation.md) for detailed evaluation results and extraction issues.

## Automated Testing

The project includes automated tests for both the FastAPI endpoints and the skill extraction functionality using Pytest.

### Running the Tests

Run the following command from the repository root:

```bash
python -m pytest -v day09_skill_gap/tests
```

### Test Results

**19 automated tests passed successfully.**

| Test Category | Test Case | Expected Result | Status |
|---|---|---|---|
| API | Successful skill-gap request | HTTP 200 | PASS |
| API | Unknown job ID | HTTP 404 | PASS |
| API | Unknown resume ID | HTTP 404 | PASS |
| API | Resume with no matching skills | HTTP 200, 0% coverage | PASS |
| API | Missing job ID | HTTP 422 | PASS |
| API | Missing resume ID | HTTP 422 | PASS |
| Skill Extraction | Detects C programming | C detected | PASS |
| Skill Extraction | Distinguishes C, C++ and C# | Correct identification | PASS |
| Skill Extraction | Detects R language | R detected | PASS |
| Skill Extraction | Does not detect ordinary R | No false detection | PASS |
| Skill Extraction | Distinguishes Node.js and JavaScript | Correct identification | PASS |
| Skill Extraction | Does not detect Go in ordinary words | No false detection | PASS |
| Skill Extraction | Detects Golang | Go detected | PASS |
| Skill Extraction | Handles empty text | Empty list returned | PASS |
| Skill Extraction | Handles non-string input | Empty list returned | PASS |
| Skill Extraction | Detects Go in "Experienced in Go" | Go detected | PASS |
| Skill Extraction | Detects Go in "Experience with Go" | Go detected | PASS |
| Skill Extraction | Detects R in "Python, R and SQL" | R detected | PASS |
| Skill Extraction | Does not detect Go in ordinary sentences | No false detection | PASS |

### Testing Summary

- **API tests:** 6 passed
- **Skill extraction tests:** 13 passed
- **Total:** 19 passed

All 19 automated tests passed successfully, validating API responses, error handling, skill extraction, and edge-case handling.

## Screenshots

### 1. Swagger API Documentation

Interactive API documentation showing the available endpoints and request schema.

![Swagger API Overview](screenshots/swagger_api_overview.png)

### 2. Successful Skill-Gap Analysis

Example of a successful API request showing 90% skill coverage.

![Successful Skill Gap API Response](screenshots/skill_gap_api_success.png)

### 3. Unknown Job ID

Demonstrates the API's handling of an invalid job identifier.

![Unknown Job ID](screenshots/unknown_job_404.png)

### 4. Unknown Resume ID

Demonstrates the API's handling of an invalid resume identifier.

![Unknown Resume ID](screenshots/unknown_resume_404.png)

### 5. Resume with No Matching Skills

Demonstrates how the system handles a valid resume with no matching required skills.

![No Matching Skills Response](screenshots/no_matching_skills_200.png)

### 6. Automated Test Results

All 19 automated API and skill-extraction tests passing.

![Pytest Results](screenshots/pytest_results.png)
