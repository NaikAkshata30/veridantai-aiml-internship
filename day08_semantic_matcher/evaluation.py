import json
from pathlib import Path

from matcher import load_data, build_models, match_job

DATA_DIR = Path(__file__).parent / "data"


def load_labels():
    with open(DATA_DIR / "relevance_labels.json", encoding="utf-8") as file:
        return json.load(file)


def precision_at_3(results, relevant_ids):
    predicted = [item["resume_id"] for item in results]
    relevant_found = sum(
        resume_id in relevant_ids for resume_id in predicted
    )
    return relevant_found / 3


def main():
    resumes, jobs = load_data()
    labels = load_labels()

    vectorizer, resume_tfidf, resume_embeddings = build_models(resumes)

    methods = [
        ("tfidf", 0.5),
        ("embedding", 0.5),
        ("hybrid", 0.25),
        ("hybrid", 0.50),
        ("hybrid", 0.75),
    ]

    print("\nDAY 8 - RESUME MATCHING EVALUATION")
    print("=" * 75)

    for method, weight in methods:
        print(f"\nMethod: {method.upper()} | Weight: {weight}")

        total_precision = 0

        for job in jobs:
            results = match_job(
                job,
                resumes,
                vectorizer,
                resume_tfidf,
                resume_embeddings,
                method,
                weight
            )

            precision = precision_at_3(results, labels[job["id"]])
            total_precision += precision

            ranked_ids = [item["resume_id"] for item in results]

            print(
                f"{job['id']} - {job['title']}: "
                f"{ranked_ids} | P@3: {precision:.3f}"
            )

        print(f"Overall Precision@3: {total_precision / len(jobs):.3f}")


if __name__ == "__main__":
    main()