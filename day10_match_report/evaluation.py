import json
from pathlib import Path

from .matcher import (
    load_data,
    build_models,
    calculate_scores
)


DATA_DIR = Path(__file__).parent / "data"

TRAIN_JOBS = ["J1", "J2", "J3"]
TEST_JOBS = ["J4", "J5"]
WEIGHTS = [0.25, 0.50, 0.75]


def load_labels():
    with open(DATA_DIR / "relevance_labels.json", encoding="utf-8") as file:
        return json.load(file)


def precision_at_3(results, relevant_ids):
    top_three = results[:3]
    relevant_found = sum(
        item["resume_id"] in relevant_ids
        for item in top_three
    )
    return relevant_found / 3


def evaluate_method(job, results, labels):
    return precision_at_3(results, labels[job["id"]])


def main():
    resumes, jobs = load_data()
    labels = load_labels()

    vectorizer, resume_tfidf, resume_embeddings = build_models(resumes)

    job_lookup = {job["id"]: job for job in jobs}

    # Step 1: Select the combined weight using training jobs only.
    print("\nDAY 10 - WEIGHT SELECTION")
    print("=" * 65)

    weight_results = {}

    for weight in WEIGHTS:
        scores = []

        for job_id in TRAIN_JOBS:
            job = job_lookup[job_id]

            results = calculate_scores(
                job,
                resumes,
                vectorizer,
                resume_tfidf,
                resume_embeddings,
                alpha=weight
            )

            scores.append(
                evaluate_method(job, results, labels)
            )

        average = sum(scores) / len(scores)
        weight_results[weight] = average

        print(
            f"Weight {weight:.2f} | "
            f"Training Precision@3: {average:.3f}"
        )

    best_weight = max(
        weight_results,
        key=weight_results.get
    )

    print(f"\nSelected combined weight: {best_weight:.2f}")

    # Step 2: Evaluate only on the two held-out jobs.
    print("\nDAY 10 - HELD-OUT TEST RESULTS")
    print("=" * 75)
    print("Job | Day 8 Hybrid | Day 9 Skill Coverage | Combined")

    totals = {
        "hybrid": 0.0,
        "skill": 0.0,
        "combined": 0.0
    }

    for job_id in TEST_JOBS:
        job = job_lookup[job_id]

        results = calculate_scores(
            job,
            resumes,
            vectorizer,
            resume_tfidf,
            resume_embeddings,
            alpha=best_weight
        )

        hybrid_results = sorted(
            results,
            key=lambda item: item["hybrid_score"],
            reverse=True
        )

        skill_results = sorted(
            results,
            key=lambda item: item["skill_coverage"],
            reverse=True
        )

        combined_results = results

        hybrid_p3 = evaluate_method(job, hybrid_results, labels)
        skill_p3 = evaluate_method(job, skill_results, labels)
        combined_p3 = evaluate_method(job, combined_results, labels)

        totals["hybrid"] += hybrid_p3
        totals["skill"] += skill_p3
        totals["combined"] += combined_p3

        print(
            f"{job_id} | {hybrid_p3:.3f} | "
            f"{skill_p3:.3f} | {combined_p3:.3f}"
        )

    print("-" * 75)
    print(
        f"Average | "
        f"{totals['hybrid'] / len(TEST_JOBS):.3f} | "
        f"{totals['skill'] / len(TEST_JOBS):.3f} | "
        f"{totals['combined'] / len(TEST_JOBS):.3f}"
    )


if __name__ == "__main__":
    main()