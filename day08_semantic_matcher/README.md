
# Day 8 – Smarter Resume Matching

## Overview

A resume-to-job matching system comparing three approaches:

1. TF-IDF with cosine similarity
2. Sentence Embeddings using all-MiniLM-L6-v2
3. Hybrid scoring combining TF-IDF and embedding similarity

The project evaluates the approaches using Precision@3 and provides a FastAPI endpoint for matching resumes against job descriptions.

## Features

- TF-IDF-based resume matching.
- Semantic matching using sentence embeddings.
- Hybrid scoring with configurable weights.
- Precision@3 evaluation.
- REST API using FastAPI.
- Model and resume representations loaded once during API startup.
- Automated API tests.

## Technologies Used

- Python 3.11
- Sentence Transformers
- all-MiniLM-L6-v2
- Scikit-learn
- NumPy
- FastAPI
- Pytest

## Project Structure

```text
day08_semantic_matcher/
│
├── data/
│   ├── resumes.json
│   ├── jobs.json
│   └── relevance_labels.json
│
├── screenshots/
│   ├── api_tfidf_success.png
│   ├── api_embedding_success.png
│   ├── api_hybrid_success.png
│   ├── api_invalid_method.png
│   ├── api_invalid_job.png
│   ├── evaluation_results.png
│   └── pytest_results.png
│
├── matcher.py
├── evaluation.py
├── evaluation.md
├── main.py
├── test_api.py
├── requirements.txt
└── README.md
```

## Installation

From the repository root:

```bash
pip install -r day08_semantic_matcher/requirements.txt
```

## Run Evaluation

```bash
python day08_semantic_matcher/evaluation.py
```

The evaluation compares TF-IDF, sentence embeddings and hybrid scoring using weights 0.25, 0.50 and 0.75.

Detailed results are available in [evaluation.md](evaluation.md).

## Run the API

From the repository root:

```bash
uvicorn main:app --reload --app-dir day08_semantic_matcher
```

Swagger documentation:

http://127.0.0.1:8000/docs

## API Usage

Endpoint:

`POST /match`

Example request:

```json
{
  "job_id": "J1",
  "method": "hybrid",
  "alpha": 0.5
}
```

Supported methods:

- `tfidf`
- `embedding`
- `hybrid`

The alpha parameter controls the TF-IDF contribution to hybrid scoring, between 0 and 1.

## API Screenshots

### TF-IDF Matching

![TF-IDF API Success](screenshots/api_tfidf_success.png)

### Sentence Embedding Matching

![Embedding API Success](screenshots/api_embedding_success.png)

### Hybrid Matching

![Hybrid API Success](screenshots/api_hybrid_success.png)

### Invalid Method Validation

![Invalid Method](screenshots/api_invalid_method.png)

### Invalid Job ID Validation

![Invalid Job ID](screenshots/api_invalid_job.png)

## Evaluation Results

![Evaluation Results](screenshots/evaluation_results.png)

See [evaluation.md](evaluation.md) for detailed Precision@3 results, ranking changes, observations and limitations.

## Automated Testing

Run:

```bash
pytest -v day08_semantic_matcher
```

Seven tests passed, covering:

- Home endpoint
- TF-IDF matching
- Embedding matching
- Hybrid matching
- Invalid matching method
- Invalid job ID
- Invalid hybrid weight

### Test Results

![Pytest Results](screenshots/pytest_results.png)

## Dataset

The project uses 20 synthetic resumes and 5 synthetic job descriptions. Relevance labels are manually assigned.

No real candidate information is used.

## Limitations

- Small synthetic dataset.
- Manually assigned relevance labels.
- Similarity scores do not guarantee candidate suitability.
- Human review is necessary before making recruitment decisions.

## Conclusion

The experiment compares lexical, semantic and hybrid resume matching. TF-IDF achieved 86.7% Precision@3, while sentence embeddings achieved 80.0% on this dataset.

Hybrid scoring achieved 86.7% with weights 0.25 and 0.50. Larger datasets are needed to assess generalization.

## Model Information

Model: `sentence-transformers/all-MiniLM-L6-v2`

Model weights are downloaded through Sentence Transformers and are not included in the repository.
