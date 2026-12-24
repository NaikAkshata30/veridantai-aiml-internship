import json
from pathlib import Path

from matcher import match_all_jobs

DATA_DIR = Path(__file__).parent / "data"

with open(DATA_DIR / "relevance_labels.json", encoding="utf-8") as file:
    relevance_labels = json.load(file)

results = match_all_jobs()

total_relevant = 0
total_retrieved = 0

print("\nPRECISION@3 EVALUATION")
print("=" * 50)

for job_id, details in results.items():
    relevant_ids = set(relevance_labels[job_id])

    top_matches = details["top_matches"]
    predicted_ids = [item["resume_id"] for item in top_matches]

    relevant_found = [
        resume_id for resume_id in predicted_ids
        if resume_id in relevant_ids
    ]

    precision = len(relevant_found) / 3

    total_relevant += len(relevant_found)
    total_retrieved += 3

    print(f"\n{job_id}: {details['job_title']}")
    print(f"Top 3: {predicted_ids}")
    print(f"Relevant found: {relevant_found}")
    print(f"Precision@3: {precision:.3f}")

overall_precision = total_relevant / total_retrieved

print("\n" + "=" * 50)
print(f"Overall Precision@3: {overall_precision:.3f}")