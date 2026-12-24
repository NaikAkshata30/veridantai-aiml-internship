
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from matcher import match_all_jobs

app = FastAPI(
    title="Resume to Job Matching API",
    description="Matches resumes with job descriptions using TF-IDF and cosine similarity.",
    version="1.0.0"
)

class MatchRequest(BaseModel):
    job_id: str = Field(
        ...,
        min_length=1,
        description="Job ID (J1 to J5)"
    )


@app.get("/")
def home():
    return {"message": "Resume Matching API is running"}


@app.post("/match")
def match_resumes(request: MatchRequest):
    results = match_all_jobs()

    if request.job_id not in results:
        raise HTTPException(
            status_code=404,
            detail="Job ID not found"
        )

    return results[request.job_id]
