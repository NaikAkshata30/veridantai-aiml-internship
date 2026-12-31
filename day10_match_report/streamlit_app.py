import streamlit as st

from day10_match_report.matcher import (
    load_data,
    build_models,
    generate_match_report
)


st.set_page_config(
    page_title="Explainable Match Report",
    page_icon="📄",
    layout="wide"
)


@st.cache_resource
def initialize():
    resumes, jobs = load_data()
    vectorizer, resume_tfidf, resume_embeddings = build_models(resumes)

    return (
        resumes,
        jobs,
        vectorizer,
        resume_tfidf,
        resume_embeddings
    )


resumes, jobs, vectorizer, resume_tfidf, resume_embeddings = initialize()


st.title("Explainable Resume Match Report")
st.write(
    "Compare resumes against job requirements using semantic similarity "
    "and skill coverage. This tool supports human review and does not "
    "make hiring decisions."
)


job_options = {
    f"{job['id']} - {job['title']}": job
    for job in jobs
}

selected_label = st.selectbox(
    "Select a job description",
    list(job_options.keys())
)

selected_job = job_options[selected_label]

top_n = st.slider(
    "Number of match reports",
    min_value=1,
    max_value=10,
    value=5
)

if st.button("Generate Match Report", type="primary"):

    reports = generate_match_report(
        selected_job,
        resumes,
        vectorizer,
        resume_tfidf,
        resume_embeddings,
        alpha=0.75,
        top_n=top_n
    )

    st.subheader("Ranked Match Reports")

    for rank, report in enumerate(reports, start=1):

        with st.container(border=True):

            st.markdown(f"### Rank {rank}: {report['resume_id']}")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Combined Score",
                f"{report['combined_score']:.4f}"
            )

            col2.metric(
                "Day 8 Hybrid Score",
                f"{report['hybrid_score']:.4f}"
            )

            col3.metric(
                "Day 9 Skill Coverage",
                f"{report['skill_coverage'] * 100:.1f}%"
            )

            st.markdown("**Matched Skills**")
            if report["matched_skills"]:
                st.write(", ".join(report["matched_skills"]))
            else:
                st.write("No matched skills detected.")

            st.markdown("**Missing Skills**")
            if report["missing_skills"]:
                st.write(", ".join(report["missing_skills"]))
            else:
                st.write("No missing skills detected.")

            st.markdown("**Explanation**")
            st.write(report["reason"])

    st.info(
        "These scores are decision-support information only. "
        "Final review must be performed by a human."
    )