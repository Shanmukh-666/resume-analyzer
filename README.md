# Resume Analyzer

## Overview

A Resume Analyzer built using Machine Learning and Streamlit.

This project analyzes resumes by extracting text from PDF files, matching skills against a predefined skill list, and comparing the resume with a job description using TF-IDF vectorization and cosine similarity. It provides an interactive Streamlit web application for real-time resume analysis.

---

## Features

- Upload resume in PDF format
- Extract and analyze resume text
- Match skills from resume
- Compare resume with job description
- Interactive Streamlit interface

---

## Technologies Used

- Python
- Streamlit
- PyPDF2
- Scikit-Learn
- Joblib

---

## Machine Learning Techniques

- Text Extraction
- Skill Matching
- TF-IDF Vectorization
- Cosine Similarity
- NLP-Based Similarity Scoring

---

## Dataset

No dataset required

This project uses uploaded resume PDF and pasted job description for analysis.

---

## Project Structure

resume-analyzer/

app.py

train_model.py

model.pkl

README.md

---

## Run Project

Install dependencies:

```bash
uv add streamlit pypdf scikit-learn joblib
```

Create model:

```bash
uv run python train_model.py
```

Run app:

```bash
uv run streamlit run app.py