import streamlit as st
import os
import re
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from docx import Document
import PyPDF2

# -----------------------------
# Text Extraction
# -----------------------------
def extract_text(uploaded_file):
    text = ""

    if uploaded_file.name.endswith(".txt"):
        text = uploaded_file.read().decode("utf-8")

    elif uploaded_file.name.endswith(".docx"):
        doc = Document(uploaded_file)
        for para in doc.paragraphs:
            text += para.text + " "

    elif uploaded_file.name.endswith(".pdf"):
        reader = PyPDF2.PdfReader(uploaded_file)
        for page in reader.pages:
            if page.extract_text():
                text += page.extract_text() + " "

    return text.lower()


# -----------------------------
# Cleaning
# -----------------------------
def clean_text(text):
    return text.lower().translate(str.maketrans('', '', string.punctuation))


# -----------------------------
# Similarity
# -----------------------------
def semantic_similarity(job_desc, resume_text):
    if not resume_text.strip():
        return 0

    vectorizer = TfidfVectorizer(stop_words="english")
    vectors = vectorizer.fit_transform([job_desc, resume_text])
    similarity = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]

    return round(similarity * 100, 2)


def skill_percentage(job_desc, resume_text):
    job_words = set(clean_text(job_desc).split())
    resume_words = set(clean_text(resume_text).split())

    if len(job_words) == 0:
        return 0

    matched = job_words.intersection(resume_words)
    return round((len(matched) / len(job_words)) * 100, 2)


def extract_experience(text):
    matches = re.findall(r"(\d+)\s*(years|yrs|year)", text.lower())
    return max([int(m[0]) for m in matches], default=0)


def calculate_probability(semantic, skill, exp):
    prob = 5 * semantic + 0.3 * skill + 1.5 * (exp * 10)
    return min(round(prob, 2), 100)


def check_fit(prob):
    return "Fit" if prob >= 65 else "Not Fit"


# -----------------------------
# UI
# -----------------------------
st.title("Interview Selection Probability")

job_desc = st.text_area("Enter Job Description")
files = st.file_uploader("Upload Resumes", accept_multiple_files=True)

if st.button("Analyze"):

    results = []

    for file in files:
        text = extract_text(file)

        semantic = semantic_similarity(job_desc, text)
        skill = skill_percentage(job_desc, text)
        exp = extract_experience(text)
        prob = calculate_probability(semantic, skill, exp)
        fit = check_fit(prob)

        results.append((file.name, semantic, skill, exp, prob, fit))

    results.sort(key=lambda x: x[4], reverse=True)

    for r in results:
        st.write(f"📄 {r[0]}")
        st.write(f"Semantic Score: {r[1]}")
        st.write(f"Skill Match: {r[2]}")
        st.write(f"Experience: {r[3]} years")
        st.write(f"Probability: {r[4]}")
        st.write(f"Status: {r[5]}")
        st.write("---")