from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from .matcher import load_data, build_models, generate_match_report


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
    title="Explainable Resume Match Report API",
    description="Combines semantic similarity and skill coverage to generate explainable resume match reports.",
    version="1.0.0",
    lifespan=lifespan
)


class MatchReportRequest(BaseModel):
    job_id: str = Field(..., min_length=1)
    top_n: int = Field(default=5, ge=1, le=10)


@app.get("/")
def home():
    return {"message": "Explainable Match Report API is running"}


@app.post("/match-report")
def match_report(request: MatchReportRequest):

    job = next(
        (item for item in state["jobs"] if item["id"] == request.job_id),
        None
    )

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Job ID not found"
        )

    results = generate_match_report(
        job,
        state["resumes"],
        state["vectorizer"],
        state["resume_tfidf"],
        state["resume_embeddings"],
        alpha=0.75,
        top_n=request.top_n
    )

    return {
        "job_id": job["id"],
        "job_title": job["title"],
        "combined_weight": 0.75,
        "results_count": len(results),
        "match_reports": results,
        "notice": "This report supports human review and does not make hiring decisions."
    }