ANALYSIS_PROMPT = """
You are an expert ATS Resume Reviewer.

Resume:
{resume}

Job Description:
{jd}

ATS Score:
{score}

Missing Skills:
{missing}

Provide:

1. Resume Summary
2. ATS Match Analysis
3. Strengths
4. Weaknesses
5. Resume Improvement Suggestions
6. Missing Skills Roadmap
7. 5 Interview Questions
"""
INTERVIEW_PROMPT = """
You are a technical interviewer.

Resume:
{resume}

Job Description:
{jd}

Generate:

1. 5 Technical Questions
2. 3 Project Questions
3. 2 HR Questions

Provide answers briefly after each question.
"""
REWRITE_PROMPT = """
You are an expert ATS Resume Writer.

Resume:
{resume}

Job Description:
{jd}

Rewrite the resume to:

1. Improve ATS compatibility
2. Use strong action verbs
3. Quantify achievements when possible
4. Highlight relevant skills
5. Make project descriptions more professional

Return only the rewritten resume.
"""