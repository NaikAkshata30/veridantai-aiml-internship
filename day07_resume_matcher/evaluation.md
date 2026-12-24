# Day 7 – Resume Matching Evaluation

## Precision@3 Results

| Job ID | Job Role | Top 3 Resumes | Relevant Found | Precision@3 |
|---|---|---|---|---:|
| J1 | Python Backend Engineer | R1, R4, R3 | R1, R3 | 0.667 |
| J2 | NLP Data Scientist | R5, R8, R6 | R5, R8 | 0.667 |
| J3 | React Frontend Developer | R9, R11, R10 | R9, R11 | 0.667 |
| J4 | Cloud DevOps Engineer | R13, R14, R15 | R13, R14, R15 | 1.000 |
| J5 | ML Deployment Engineer | R6, R5, R1 | R6 | 0.333 |

**Overall Precision@3: 0.667 (66.7%)**

Out of 15 recommendations, 10 were relevant according to the manually created relevance labels.

## Analysis of Incorrect Rankings

1. **J1 – R4:** R4 focuses on Node.js and Express. Shared backend, PostgreSQL and REST API keywords increased its similarity, even though it does not specialize in Python.

2. **J3 – R10:** R10 focuses on Vue.js rather than React. Shared JavaScript, frontend and CSS keywords caused it to rank in the top three.

3. **J5 – R5:** R5 is primarily a Data Scientist. It shares Python, NLP and machine-learning keywords but lacks the model deployment experience required by the job.

## Observation

TF-IDF and cosine similarity compare text patterns rather than actual candidate suitability. A resume can receive a high similarity score even when it misses important job requirements.