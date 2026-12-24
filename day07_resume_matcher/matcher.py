
import json
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from preprocess import clean_text


DATA_DIR = Path(__file__).parent / "data"


def load_data():
    """Load resumes and job descriptions from JSON files."""

    with open(DATA_DIR / "resumes.json", encoding="utf-8") as file:
        resumes = json.load(file)

    with open(DATA_DIR / "jobs.json", encoding="utf-8") as file:
        jobs = json.load(file)

    return resumes, jobs


def match_job(job, resumes, vectorizer, resume_vectors):
    """Rank resumes against one job description."""

    job_text = clean_text(job["text"])

    job_vector = vectorizer.transform([job_text])

    # Calculate similarity between the job and every resume
    scores = cosine_similarity(job_vector, resume_vectors)[0]

    results = []

    for index, resume in enumerate(resumes):
        # Find terms present in both the job and resume vectors
        job_terms = job_vector.indices
        resume_terms = resume_vectors[index].indices

        common_indices = set(job_terms).intersection(resume_terms)

        # Rank shared keywords by their combined TF-IDF importance
        matched_keywords = sorted(
            common_indices,
            key=lambda term: (
                job_vector[0, term] * resume_vectors[index, term]
            ),
            reverse=True
        )

        feature_names = vectorizer.get_feature_names_out()

        keywords = [
            feature_names[term]
            for term in matched_keywords[:10]
        ]

        results.append({
            "resume_id": resume["id"],
            "similarity_score": round(float(scores[index]), 4),
            "matched_keywords": keywords
        })

    # Highest similarity first
    results.sort(
        key=lambda item: item["similarity_score"],
        reverse=True
    )

    return results[:3]


def match_all_jobs():
    """Generate top-three resume matches for every job."""

    resumes, jobs = load_data()

    # Clean all resume and job descriptions
    resume_texts = [
        clean_text(resume["text"])
        for resume in resumes
    ]

    job_texts = [
        clean_text(job["text"])
        for job in jobs
    ]

    # Fit TF-IDF on the combined document collection
    all_texts = resume_texts + job_texts

    vectorizer = TfidfVectorizer(stop_words="english")
    all_vectors = vectorizer.fit_transform(all_texts)

    # Separate resume vectors from job vectors
    resume_vectors = all_vectors[:len(resumes)]

    all_results = {}

    for job in jobs:
        all_results[job["id"]] = {
            "job_title": job["title"],
            "top_matches": match_job(
                job,
                resumes,
                vectorizer,
                resume_vectors
            )
        }

    return all_results


if __name__ == "__main__":
    results = match_all_jobs()

    for job_id, details in results.items():
        print(f"\n{job_id}: {details['job_title']}")
        print("-" * 50)

        for match in details["top_matches"]:
            print(
                f"Resume: {match['resume_id']} | "
                f"Score: {match['similarity_score']} | "
                f"Keywords: {', '.join(match['matched_keywords'])}"
            )
