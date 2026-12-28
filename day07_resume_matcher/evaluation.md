# Day 7 – Resume Matching Evaluation

## Precision@3 Results

| Job ID | Job Role | Top 3 Resumes | Relevant Found | Precision@3 |
|---|---|---|---|---:|
| J1 | Python Backend Engineer | R1, R4, R3 | R1, R4, R3 | 1.000 |
| J2 | NLP Data Scientist | R5, R8, R6 | R5, R8, R6 | 1.000 |
| J3 | React Frontend Developer | R9, R11, R10 | R9, R11 | 0.667 |
| J4 | Cloud DevOps Engineer | R13, R14, R15 | R13, R14, R15 | 1.000 |
| J5 | ML Deployment Engineer | R6, R5, R1 | R6, R5 | 0.667 |

**Overall Precision@3: 0.867 (86.7%)**

Out of 15 recommendations, 13 were relevant according to the manually created relevance labels.

## Analysis of Incorrect Rankings

1. **J3 – R10:** R10 focuses on Vue.js rather than React. Shared JavaScript, frontend and CSS keywords increased its similarity score.
2. **J5 – R1:** R1 focuses on Python backend development. Although it shares FastAPI, Docker and Python keywords, it lacks specific machine learning model deployment experience.

## Observation

TF-IDF and cosine similarity compare textual patterns rather than actual candidate suitability. A resume may receive a high similarity score because of shared keywords even when it does not satisfy important job requirements. Human review is therefore necessary.