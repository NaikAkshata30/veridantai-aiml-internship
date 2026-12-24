# Resume-to-Job Matching System

A Natural Language Processing (NLP) application that ranks resumes against job descriptions using **TF-IDF Vectorization** and **Cosine Similarity**. The system identifies the top three matching resumes for each job and provides similarity scores and matched keywords.

## Overview

Recruitment processes often involve reviewing numerous resumes against multiple job requirements. This project explores an automated text-matching approach to support the initial resume screening process.

The application processes synthetic resume data and job descriptions, converts textual information into numerical representations, calculates similarity scores, and ranks candidates according to their relevance to each job description.

A REST API built with FastAPI exposes the matching functionality for external access and testing.

## Key Features

- Synthetic dataset containing 15 resumes and 5 job descriptions across multiple technical roles.
- Text preprocessing and normalization.
- TF-IDF-based feature extraction.
- Cosine similarity-based resume ranking.
- Top-three resume recommendations for each job.
- Matched keyword identification.
- Precision@3 evaluation using manually prepared relevance labels.
- Fairness considerations through exclusion of specified personal attributes.
- REST API implementation using FastAPI.
- Automated API testing using Pytest.
- Input validation and error handling.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | NumPy, Pandas |
| NLP and Feature Extraction | Scikit-learn, TF-IDF |
| Similarity Measurement | Cosine Similarity |
| API Framework | FastAPI |
| ASGI Server | Uvicorn |
| Testing | Pytest, HTTPX |
| Data Format | JSON |

## Project Architecture

The system follows a sequential text-processing and matching workflow:

1. **Data Loading:** Load synthetic resumes, job descriptions and manually prepared relevance labels.
2. **Text Preprocessing:** Convert text to lowercase, remove unnecessary punctuation and normalize whitespace.
3. **Feature Extraction:** Apply TF-IDF vectorization to transform textual documents into numerical feature vectors.
4. **Similarity Calculation:** Calculate cosine similarity between job description vectors and resume vectors.
5. **Resume Ranking:** Sort resumes by similarity score and select the top three matches.
6. **Keyword Identification:** Extract common terms contributing to the similarity between each resume and job description.
7. **Evaluation:** Compare recommendations against manually prepared relevance labels using Precision@3.

## Dataset

The project uses entirely synthetic data created for experimentation and evaluation.

| Dataset | Records | Description |
|---|---:|---|
| Resumes | 15 | Synthetic technical resumes |
| Job Descriptions | 5 | Job descriptions across multiple technical roles |
| Relevance Labels | 5 sets | Manually defined relevant resume IDs for each job |

No real candidate information is used.

## Evaluation

The system is evaluated using **Precision@3**, which measures the proportion of relevant resumes among the three highest-ranked recommendations.

\[
Precision@3 = \frac{\text{Relevant resumes in top 3}}{3}
\]

### Precision@3 Results

| Job ID | Job Role | Top 3 Resumes | Relevant Found | Precision@3 |
|---|---|---|---|---:|
| J1 | Python Backend Engineer | R1, R4, R3 | R1, R3 | 0.667 |
| J2 | NLP Data Scientist | R5, R8, R6 | R5, R8 | 0.667 |
| J3 | React Frontend Developer | R9, R11, R10 | R9, R11 | 0.667 |
| J4 | Cloud DevOps Engineer | R13, R14, R15 | R13, R14, R15 | 1.000 |
| J5 | ML Deployment Engineer | R6, R5, R1 | R6 | 0.333 |

**Overall Precision@3: 0.667 (66.7%)**

The relevance labels were manually prepared before running the matching algorithm. Detailed results and incorrect ranking analysis are documented in `evaluation_notes.md`.

## Fairness and Bias Considerations

The matching process excludes the following personal attributes:

- **Name:** Candidate names are not included.
- **Gender:** Gender information is not collected or used.
- **Age:** Age information is not collected or used.
- **College:** College or educational institution names are not included or used for ranking.

Although excluding these attributes helps reduce direct discrimination, it does not guarantee unbiased results. Keyword-based ranking may favour certain writing styles, overlook transferable skills and undervalue candidates with non-traditional experience.

The system is intended to assist human reviewers and should not be used as the sole basis for recruitment decisions.

Further discussion is available in `fairness_notes.md`.

## REST API

The application provides a REST API using FastAPI.

### Endpoint

`POST /match`

**Request Body**

```json
{
  "job_id": "J1"
}
```

**Response Structure**

The API returns:

- Job title
- Top three matching resume IDs
- Similarity scores
- Matched keywords

### HTTP Status Codes

| Status Code | Description |
|---|---|
| 200 | Matching results returned successfully |
| 404 | Requested job ID does not exist |
| 422 | Invalid request input |

### Running the API

Start the application:

```bash
uvicorn main:app --reload
```

Access the interactive API documentation:

`http://127.0.0.1:8000/docs`

## Screenshots

### API – Successful Resume Matching
![Successful API Response](screenshots/api_match_success.png)

### API – Invalid Job ID
![Invalid Job ID Response](screenshots/api_invalid_job.png)

### Pytest Results
![Pytest Results](screenshots/pytest_results.png)

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- pip

### 1. Clone the Repository

```bash
git clone https://github.com/NaikAkshata30/veridantai-aiml-internship
cd  veridantai-aiml-internship\day07_resume_matcher
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Matching System

```bash
python matcher.py
```

### 5. Run the Evaluation

```bash
python evaluation.py
```

### 6. Start the API

```bash
uvicorn main:app --reload
```

## Testing

Automated API tests are implemented using Pytest.

Execute the test suite:

```bash
pytest -v test_api.py
```

The test suite covers:

1. Home endpoint availability.
2. Successful matching for a valid job ID.
3. Handling of invalid job IDs.
4. Validation of empty job IDs.
5. Structure of the top-three matching response.

**Test Result: 5 tests passed.**

## Project Structure

```text
day07_resume_matcher/
│
├── data/
│   ├── resumes.json
│   ├── jobs.json
│   └── relevance_labels.json
│
├── screenshots/
│
├── preprocess.py
├── test_preprocess.py
├── matcher.py
├── evaluation.py
├── evaluation_notes.md
├── fairness_notes.md
├── main.py
├── test_api.py
├── requirements.txt
└── README.md
```

## Limitations

- TF-IDF relies on textual overlap and does not understand semantic meaning or context.
- Similarity scores do not directly measure candidate qualifications or practical ability.
- Keyword-based matching may produce false-positive and false-negative recommendations.
- The evaluation is based on a small synthetic dataset and manually assigned relevance labels.
- Results should not be interpreted as validated hiring recommendations.

