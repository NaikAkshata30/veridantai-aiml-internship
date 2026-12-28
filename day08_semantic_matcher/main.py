from contextlib import asynccontextmanager
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from matcher import load_data, build_models, match_job


state = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    resumes, jobs = load_data()
    vectorizer, resume_tfidf, resume_embeddings = build_models(resumes)

    state["resumes"] = resumes
    state["jobs"] = jobs
    state["vectorizer"] = vectorizer
    state["resume_tfidf"] = resume_tfidf
    state["resume_embeddings"] = resume_embeddings

    yield

    state.clear()


app = FastAPI(
    title="Semantic Resume to Job Matching API",
    description="Matches resumes using TF-IDF, sentence embeddings and hybrid scoring.",
    version="2.0.0",
    lifespan=lifespan,
)


class MatchRequest(BaseModel):
    job_id: str = Field(..., min_length=1)
    method: Literal["tfidf", "embedding", "hybrid"] = "hybrid"
    alpha: float = Field(default=0.5, ge=0.0, le=1.0)


@app.get("/")
def home():
    return {"message": "Resume Matching API is running"}


@app.post("/match")
def match_resumes(request: MatchRequest):

    job = next(
        (j for j in state["jobs"] if j["id"] == request.job_id),
        None
    )

    if job is None:
        raise HTTPException(status_code=404, detail="Job ID not found")

    results = match_job(
        job,
        state["resumes"],
        state["vectorizer"],
        state["resume_tfidf"],
        state["resume_embeddings"],
        method=request.method,
        weight=request.alpha,
    )

    return {
        "job_id": job["id"],
        "job_title": job["title"],
        "method": request.method,
        "alpha": request.alpha,
        "top_matches": results,
    }