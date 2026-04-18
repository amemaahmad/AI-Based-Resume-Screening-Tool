import streamlit as st
import nltk
import os
from extractor import extract_text_from_pdf
from text_utils import clean_text
from matcher import calculate_similarity

nltk.download('stopwords')
nltk.download('punkt')

st.set_page_config(page_title="Upload Resume", page_icon="📄")

st.title("📄 Upload Your Resume")
st.subheader("Get instant AI screening results")

resume_file = st.file_uploader("Upload Resume (PDF only)", type=["pdf"])
job_description = st.text_area("Paste the Job Description")

if st.button("🔍 Analyze Resume"):
    if resume_file is None or job_description.strip() == "":
        st.warning("Please upload a resume and enter job description.")
    else:
        with open("temp_resume.pdf", "wb") as f:
            f.write(resume_file.read())
        resume_raw = extract_text_from_pdf("temp_resume.pdf")
        resume_clean = clean_text(resume_raw)
        jd_clean = clean_text(job_description)
        score = calculate_similarity(resume_clean, jd_clean)

        st.success(f"✅ Match Score: {score}%")
        if score >= 80:
            st.balloons()
            st.markdown("🎯 Great match! You're ready to apply!")
        elif score >= 50:
            st.info("🛠 Improve your resume with more relevant keywords.")
        else:
            st.error("❌ Poor match. Try tailoring your resume.")

        os.remove("temp_resume.pdf")
