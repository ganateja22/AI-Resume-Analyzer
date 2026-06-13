import streamlit as st

from utils import (
    extract_text_from_pdf,
    extract_skills,
    calculate_ats_score
)
from llm import get_ai_analysis
from prompts import (
    ANALYSIS_PROMPT,
    INTERVIEW_PROMPT,
    REWRITE_PROMPT
)


st.title("AI Resume Analyzer")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)
jd = st.text_area(
    "Paste Job Description Here"
)
if uploaded_file is not None:

    if st.button("Analyze Resume"):

        # Extract Resume Text
        resume_text = extract_text_from_pdf(
            uploaded_file
        )

        # Extract Skills
        resume_skills = extract_skills(
            resume_text
        )

        jd_skills = extract_skills(
            jd
        )

        # ATS Score
        score, matched, missing = calculate_ats_score(
            resume_skills,
            jd_skills
        )

        # AI Review
        prompt = ANALYSIS_PROMPT.format(
            resume=resume_text,
            jd=jd,
            score=score,
            missing=", ".join(missing)
        )

        ai_feedback = get_ai_analysis(
            prompt
        )

        # ATS Score Display
        st.subheader("ATS Score")

        st.progress(score / 100)

        st.success(f"{score}%")

        # Resume Skills
        st.subheader("Resume Skills")
        st.write(resume_skills)

        # JD Skills
        st.subheader("JD Skills")
        st.write(jd_skills)

        # Matched Skills
        st.subheader("Matched Skills")

        for skill in matched:
            st.write(f"✅ {skill}")

        # Missing Skills
        st.subheader("Missing Skills")

        for skill in missing:
            st.write(f"❌ {skill}")

        # AI Feedback
        st.subheader("AI Resume Review")

        st.markdown(ai_feedback)

        # Interview Questions
        question_prompt = INTERVIEW_PROMPT.format(
            resume=resume_text,
            jd=jd
        )

        questions = get_ai_analysis(
            question_prompt
        )

        st.subheader("Interview Questions")

        st.markdown(questions)

        # Resume Rewrite
        rewrite_prompt = REWRITE_PROMPT.format(
            resume=resume_text,
            jd=jd
        )

        rewritten_resume = get_ai_analysis(
            rewrite_prompt
        )

        st.subheader("ATS Optimized Resume")

        st.markdown(rewritten_resume)

        # Resume Text
        st.subheader("Extracted Resume Text")

        st.text_area(
            "Resume Content",
            resume_text,
            height=300
        )

        # Skills Found
        st.subheader("Skills Found")

        for skill in resume_skills:
            st.write(f"✅ {skill}")