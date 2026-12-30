from .skill_extractor import extract_skills


def calculate_skill_gap(resume_text, job_text):
    """
    Compare extracted resume skills with required job skills.

    Returns matched skills, missing skills and coverage percentage.
    """

    resume_skills = set(extract_skills(resume_text))
    required_skills = set(extract_skills(job_text))

    matched_skills = sorted(resume_skills & required_skills)
    missing_skills = sorted(required_skills - resume_skills)

    if not required_skills:
        coverage = 0.0
    else:
        coverage = (
            len(matched_skills) / len(required_skills)
        ) * 100

    return {
        "required_skills": sorted(required_skills),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "coverage_percentage": round(coverage, 2)
    }