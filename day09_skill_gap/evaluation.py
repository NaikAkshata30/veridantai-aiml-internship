import json
from pathlib import Path

from day09_skill_gap.skill_extractor import extract_skills


DATA_DIR = Path(__file__).parent / "data"


def evaluate_extraction():
    with open(DATA_DIR / "resumes.json", encoding="utf-8") as file:
        resumes = json.load(file)

    with open(DATA_DIR / "manual_labels.json", encoding="utf-8") as file:
        manual_labels = json.load(file)

    total_tp = 0
    total_fp = 0
    total_fn = 0

    for resume in resumes:
        resume_id = resume["id"]

        if resume_id not in manual_labels:
            continue

        actual = set(manual_labels[resume_id])
        predicted = set(extract_skills(resume["text"]))

        tp = actual & predicted
        fp = predicted - actual
        fn = actual - predicted

        total_tp += len(tp)
        total_fp += len(fp)
        total_fn += len(fn)

        print(f"\n{resume_id}")
        print("True Positives:", sorted(tp))
        print("False Positives:", sorted(fp))
        print("False Negatives:", sorted(fn))

    precision = (
        total_tp / (total_tp + total_fp)
        if total_tp + total_fp else 0
    )

    recall = (
        total_tp / (total_tp + total_fn)
        if total_tp + total_fn else 0
    )

    print("\n========== EVALUATION SUMMARY ==========")
    print("True Positives:", total_tp)
    print("False Positives:", total_fp)
    print("False Negatives:", total_fn)
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")


if __name__ == "__main__":
    evaluate_extraction()
