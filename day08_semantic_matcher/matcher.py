import json
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DATA_DIR = Path(__file__).parent / "data"
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

# Load the embedding model only once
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


def get_scores(
    job,
    vectorizer,
    resume_tfidf,
    resume_embeddings,
    method="tfidf",
    weight=0.5
):
    job_text = job["text"]

    job_tfidf = vectorizer.transform([job_text])
    tfidf_scores = cosine_similarity(
        job_tfidf, resume_tfidf
    )[0]

    # Return immediately for TF-IDF.
    # No sentence embedding is generated for this method.
    if method == "tfidf":
        return tfidf_scores

    # Generate job embedding only when required.
    job_embedding = embedding_model.encode(
        [job_text],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    embedding_scores = cosine_similarity(
        job_embedding, resume_embeddings
    )[0]

    if method == "embedding":
        return embedding_scores

    if method == "hybrid":
        return (
            weight * tfidf_scores
            + (1 - weight) * embedding_scores
        )

    raise ValueError("Invalid matching method")



def match_job(
    job,
    resumes,
    vectorizer,
    resume_tfidf,
    resume_embeddings,
    method="tfidf",
    weight=0.5
):
    scores = get_scores(
        job,
        vectorizer,
        resume_tfidf,
        resume_embeddings,
        method,
        weight
    )

    ranked_indices = np.argsort(scores)[::-1][:3]

    results = []

    for index in ranked_indices:
        results.append({
            "resume_id": resumes[index]["id"],
            "similarity_score": round(float(scores[index]), 4)
        })

    return results


def match_all_jobs(method="tfidf", weight=0.5):
    resumes, jobs = load_data()

    vectorizer, resume_tfidf, resume_embeddings = build_models(
        resumes
    )

    all_results = {}

    for job in jobs:
        all_results[job["id"]] = {
            "job_title": job["title"],
            "top_matches": match_job(
                job,
                resumes,
                vectorizer,
                resume_tfidf,
                resume_embeddings,
                method,
                weight
            )
        }

    return all_results