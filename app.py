import pickle
import re
import streamlit as st
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="Resume Analyzer", page_icon="📄", layout="centered")

with open("model.pkl", "rb") as f:
    data = pickle.load(f)

skills = data["skills"]

st.title("📄 Resume Analyzer")
st.write("Upload your resume and paste a job description to see skill match and similarity score.")

uploaded_file = st.file_uploader("Upload Resume PDF", type=["pdf"])
job_desc = st.text_area("Paste Job Description", height=200)

def extract_text_from_pdf(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + " "
    return text

def normalize_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s+.#]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text

if uploaded_file:
    resume_text = extract_text_from_pdf(uploaded_file)
    resume_text_clean = normalize_text(resume_text)

    found_skills = []
    for skill in skills:
        if skill.lower() in resume_text_clean:
            found_skills.append(skill)

    missing_skills = [skill for skill in skills if skill not in found_skills]

    st.subheader("Resume Skill Match")
    st.write(f"Skills found: {len(found_skills)}")
    st.write(f"Missing skills: {len(missing_skills)}")

    if found_skills:
        st.success("Matched Skills")
        st.write(", ".join(found_skills))

    if missing_skills:
        st.warning("Skills Not Found")
        st.write(", ".join(missing_skills[:20]))

    if job_desc.strip():
        jd_clean = normalize_text(job_desc)

        vectorizer = TfidfVectorizer(stop_words="english")
        tfidf_matrix = vectorizer.fit_transform([resume_text_clean, jd_clean])
        score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0] * 100

        st.subheader("Resume - Job Description Match")
        st.write(f"Match Score: {score:.2f}%")

        if score >= 60:
            st.success("Good match for the job description")
        elif score >= 40:
            st.info("Moderate match for the job description")
        else:
            st.error("Low match for the job description")