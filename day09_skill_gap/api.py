import json
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from .skill_gap import calculate_skill_gap


DATA_DIR = Path(__file__).parent / "data"


def load_json(filename):
    with open(DATA_DIR / filename, encoding="utf-8") as file:
        return json.load(file)


resumes = load_json("resumes.json")
jobs = load_json("jobs.json")

resume_lookup = {resume["id"]: resume for resume in resumes}
job_lookup = {job["id"]: job for job in jobs}


app = FastAPI(
    title="Skill Gap Analysis API",
    description="Compares resume skills with job requirements.",
    version="1.0.0"
)


class SkillGapRequest(BaseModel):
    job_id: str = Field(
        ...,
        min_length=1,
        description="Job ID (J1 to J5)"
    )

    resume_id: str = Field(
        ...,
        min_length=1,
        description="Resume ID (R1 to R20)"
    )


@app.get("/")
def home():
    return {"message": "Skill Gap Analysis API is running"}


@app.post("/skill-gap")
def skill_gap(request: SkillGapRequest):

    if request.job_id not in job_lookup:
        raise HTTPException(
            status_code=404,
            detail="Job ID not found"
        )

    if request.resume_id not in resume_lookup:
        raise HTTPException(
            status_code=404,
            detail="Resume ID not found"
        )

    job = job_lookup[request.job_id]
    resume = resume_lookup[request.resume_id]

    result = calculate_skill_gap(
        resume["text"],
        job["text"]
    )

    return {
        "job_id": request.job_id,
        "job_title": job["title"],
        "resume_id": request.resume_id,
        **result
    }