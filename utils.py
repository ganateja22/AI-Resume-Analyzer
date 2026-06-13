from pypdf import PdfReader

SKILLS_DB = [
    "Python",
    "SQL",
    "AWS",
    "Azure",
    "Docker",
    "Git",
    "GitHub",
    "FastAPI",
    "Streamlit",
    "Machine Learning",
    "Deep Learning",
    "Generative AI",
    "LangChain",
    "LangGraph",
    "Pandas",
    "NumPy"
]

def extract_text_from_pdf(pdf_file):

    reader = PdfReader(pdf_file)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text


def extract_skills(text):

    found_skills = []

    text = text.lower()

    for skill in SKILLS_DB:

        if skill.lower() in text:

            found_skills.append(skill)

    return found_skills
def calculate_ats_score(resume_skills, jd_skills):

    matched = []
    missing = []

    for skill in jd_skills:

        if skill in resume_skills:
            matched.append(skill)

        else:
            missing.append(skill)

    if len(jd_skills) == 0:
        score = 0
    else:
        score = int(
            (len(matched) / len(jd_skills)) * 100
        )

    return score, matched, missing 