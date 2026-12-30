
# Day 8 – Semantic Resume Matching Evaluation

## 1. Objective

Compare three resume-matching approaches:
- TF-IDF
- Sentence Embeddings using all-MiniLM-L6-v2
- Hybrid scoring combining TF-IDF and sentence embedding scores

Precision@3 is used to evaluate the top three resume recommendations for each job.

## 2. Overall Results

| Matching Method | Overall Precision@3 |
|---|---:|
| TF-IDF | 86.7% |
| Sentence Embeddings | 80.0% |
| Hybrid (alpha = 0.25) | 86.7% |
| Hybrid (alpha = 0.50) | 86.7% |
| Hybrid (alpha = 0.75) | 80.0% |

## 3. Per-Job Results

| Job ID | TF-IDF | Embedding | Hybrid 0.25 | Hybrid 0.50 | Hybrid 0.75 |
|---|---:|---:|---:|---:|---:|
| J1 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| J2 | 1.000 | 0.667 | 1.000 | 1.000 | 1.000 |
| J3 | 0.667 | 0.667 | 0.667 | 0.667 | 0.667 |
| J4 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| J5 | 0.667 | 0.667 | 0.667 | 0.667 | 0.333 |

## 4. Ranking Changes

**J1 – Python Backend Engineer**

- TF-IDF ranked R4 in the top three.
- Embedding and hybrid methods with alpha 0.25 and 0.50 ranked R16 instead.
- R16 describes Python backend development using different wording, which semantic matching can recognize.

**J2 – NLP Data Scientist**

- TF-IDF ranked R6 third.
- Embedding matching ranked R17 instead.
- R17 describes language-data analysis and predictive modelling using different phrases.

**J5 – Machine Learning Deployment Engineer**

- TF-IDF ranked R1 second.
- Embedding matching ranked R20 instead.
- R20 describes production AI deployment and inference services.

## 5. Observations

1. TF-IDF achieved 86.7% overall Precision@3.
2. Sentence embeddings achieved 80.0%.
3. Hybrid weights 0.25 and 0.50 achieved the same result as TF-IDF.
4. Hybrid weight 0.75 reduced performance to 80.0%.
5. Sentence embeddings identified some semantically similar resumes that used different wording.
6. The hybrid approach combines lexical and semantic similarity, but its performance depends on the selected weight.


### Why J5 drops at Hybrid Weight 0.75

For J5 (Machine Learning Deployment Engineer), Precision@3 decreases from 0.667 to 0.333 when the TF-IDF weight increases to 0.75.

At this weight, lexical similarity has a stronger influence than semantic similarity. R13, a Cloud DevOps profile, enters the top three because it shares terms such as Docker and deployment with the job description. However, it does not have the specific machine learning model deployment experience required by J5.

This illustrates how greater emphasis on keyword overlap can favour profiles with related infrastructure terminology over candidates with more relevant ML deployment experience.


## 6. Limitations

- The dataset contains only 20 synthetic resumes and 5 synthetic job descriptions.
- Relevance labels are manually assigned and may contain subjective judgments.
- Results on a small synthetic dataset may not generalize to real recruitment data.
- Similarity scores measure textual similarity, not actual candidate suitability.
- Human review is necessary before making recruitment decisions.

## 7. Conclusion

The experiment shows that sentence embeddings can identify relevant descriptions even when they use different words. However, they did not outperform TF-IDF on this dataset.

Hybrid scoring provided comparable performance at alpha values of 0.25 and 0.50. Further evaluation using a larger and more diverse dataset is required to determine which method generalizes best.
