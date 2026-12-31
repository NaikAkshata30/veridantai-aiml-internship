import json
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .skill_extractor import extract_skills


DATA_DIR = Path(__file__).parent / "data"
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

embedding_model = SentenceTransformer(MODEL_NAME)


def load_data():
    with open(DATA_DIR / "resumes.json", encoding="utf-8") as file:
        resumes = json.load(file)

    with open(DATA_DIR / "jobs.json", encoding="utf-8") as file:
        jobs = json.load(file)

    return resumes, jobs


def build_models(resumes):
    resume_texts = [resume["text"] for resume in resumes]

    vectorizer = TfidfVectorizer(stop_words="english")
    resume_tfidf = vectorizer.fit_transform(resume_texts)

    resume_embeddings = embedding_model.encode(
        resume_texts,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return vectorizer, resume_tfidf, resume_embeddings


def calculate_scores(
    job,
    resumes,
    vectorizer,
    resume_tfidf,
    resume_embeddings,
    alpha=0.5
):
    job_text = job["text"]

    job_tfidf = vectorizer.transform([job_text])

    tfidf_scores = cosine_similarity(
        job_tfidf, resume_tfidf
    )[0]

    job_embedding = embedding_model.encode(
        [job_text],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    embedding_scores = cosine_similarity(
        job_embedding, resume_embeddings
    )[0]
    
    embedding_scores = (embedding_scores + 1.0) / 2.0

    # Day 8 hybrid score, using its existing 0.5 weight.
    hybrid_scores = (
        0.5 * tfidf_scores
        + 0.5 * embedding_scores
    )

    required_skills = set(extract_skills(job_text))

    results = []

    for index, resume in enumerate(resumes):
        resume_skills = set(extract_skills(resume["text"]))

        matched_skills = sorted(
            resume_skills & required_skills
        )

        missing_skills = sorted(
            required_skills - resume_skills
        )

        if required_skills:
            skill_coverage = (
                len(matched_skills) / len(required_skills)
            )
        else:
            skill_coverage = 0.0

        hybrid_score = float(hybrid_scores[index])

        combined_score = (
            alpha * hybrid_score
            + (1 - alpha) * skill_coverage
        )

        if matched_skills and missing_skills:
            reason = (
                f"Matches {len(matched_skills)} of "
                f"{len(required_skills)} required skills, "
                "with additional semantic similarity."
            )
        elif matched_skills:
            reason = (
                "Matches all detected required skills, "
                "with additional semantic similarity."
            )
        else:
            reason = (
                "No required skills were detected, but "
                "the semantic score contributes to the match."
            )

        results.append({
            "resume_id": resume["id"],
            "combined_score": round(combined_score, 4),
            "hybrid_score": round(hybrid_score, 4),
            "skill_coverage": round(skill_coverage, 4),
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "reason": reason
        })

    results.sort(
        key=lambda item: item["combined_score"],
        reverse=True
    )

    return results


def generate_match_report(
    job,
    resumes,
    vectorizer,
    resume_tfidf,
    resume_embeddings,
    alpha=0.5,
    top_n=5
):
    results = calculate_scores(
        job,
        resumes,
        vectorizer,
        resume_tfidf,
        resume_embeddings,
        alpha
    )

    return results[:top_n]