import streamlit as st
from docx import Document
import fitz  # PyMuPDF for PDF
from io import BytesIO
from dashboards.generate_pdf_resume import generate_pdf_resume
from dashboards.resume_templates import resume_template_section
#from dashboards.fill_template import fill_resume_template
from dashboards.select_templates import show_template_gallery
from dashboards.feedback import submit_feedback
from dashboards.notifications import show_notifications
# dashboards/user_dashboard.py



def user_dashboard(option):
    st.title("👩‍💼 User Dashboard")

    # 📤 Upload Resume & Job Matching
    if option == "📤 Upload Resume":
        st.header("Upload Your Resume")
        uploaded_file = st.file_uploader("Upload Resume (PDF/DOCX)", type=["pdf", "docx"])

        if uploaded_file:
            resume_text = extract_text_from_resume(uploaded_file)

            if "Unsupported" in resume_text:
                st.error("❌ Unsupported file format.")
                return

            matched = match_jobs(resume_text)

            if matched:
                st.success("🎯 Jobs Matched with your resume:")
                for job in matched:
                    st.markdown(f"- *{job['title']}* in {job['city']}")
            else:
                st.warning("❌ No jobs matched.")
                st.markdown("### ✨ Suggestions to Improve Resume")
                st.write("- Add more technical skills (e.g. Python, SQL)")
                st.write("- Include project details")
                st.download_button("⬇ Download Improved Resume", "Improved resume content...", file_name="improved_resume.txt")

    elif option == "🔍 Job Suggestions":
        st.header("🔍 AI Job Suggestions Filtered by City, Title, and Skill")

        # Filter inputs
        city = st.text_input("🏙 Enter city", key="city_filter")
        title_keyword = st.text_input("💼 Enter job title keyword (optional)", key="title_filter")
        skill_keyword = st.text_input("🛠 Enter skill keyword (optional)", key="skill_filter")

        # Dummy job database (replace with your real job data)
        JOB_DATABASE = [
            {"title": "Data Analyst", "city": "Lahore", "skills": ["Python", "Excel", "SQL"]},
            {"title": "AI Engineer", "city": "Karachi", "skills": ["Python", "TensorFlow", "Deep Learning"]},
            {"title": "Frontend Developer", "city": "Lahore", "skills": ["HTML", "CSS", "React"]},
            {"title": "HR Assistant", "city": "Islamabad", "skills": ["Communication", "Recruitment"]},
        ]

        # Filtering logic
        if city:
            filtered_jobs = []
            for job in JOB_DATABASE:
                if city.lower() in job["city"].lower():
                    if title_keyword and title_keyword.lower() not in job["title"].lower():
                        continue
                    if skill_keyword and not any(skill_keyword.lower() in skill.lower() for skill in job["skills"]):
                        continue
                    filtered_jobs.append(job)

            if filtered_jobs:
                st.success(f"✅ Found {len(filtered_jobs)} job(s) in {city.title()}:")
                for job in filtered_jobs:
                    st.markdown(f"🔹 {job['title']}** — {job['city']}  \nRequired Skills: {', '.join(job['skills'])}")
            else:
                st.warning("🚫 No jobs match your search criteria.")
        else:
            st.info("ℹ Please enter a city to search for jobs.")
    elif option == "📋 Generate Resume":
         resume_template_section()
    elif option == "📣 Feedback":

     submit_feedback()

    elif option == "📋 Select Templates":
        show_template_gallery()


    # Inside your menu logic
    elif option == "🔔 Notifications":
     show_notifications()
    elif option == "📚 Learning Resources":
        st.subheader("📚 Learning Resources")
        st.info("🚧 This feature is under development.")
        st.markdown("""
        In the future, this section will:
        - Analyze your resume or job interest
        - Identify missing skills
        - Recommend personalized learning resources such as:
            - 🎥 YouTube tutorials
            - 📘 PDF guides
            - 🎓 Online courses
            - 💡 Practice projects and GitHub repositories
        """)
    elif option == "🛠 Improve Resume":
        st.header("🛠 Resume Improvement Suggestions")
        uploaded_file = st.file_uploader("Upload Resume (PDF or DOCX)", type=["pdf", "docx"])

        if uploaded_file:
            if "resume_text" not in st.session_state:
                st.session_state.resume_text = extract_text_from_resume(uploaded_file)
                st.session_state.analyzed = False
                st.session_state.suggestions = []
                st.session_state.accepted = []

            if "Unsupported" in st.session_state.resume_text:
                st.error("❌ Unsupported file format.")
                return

            st.subheader("📋 Extracted Resume Content (Preview)")
            st.text_area("Resume Content", st.session_state.resume_text, height=250)

            if not st.session_state.analyzed:
                if st.button("🔧 Analyze Resume"):
                    st.session_state.suggestions = analyze_resume(st.session_state.resume_text)
                    st.session_state.analyzed = True
            else:
                st.subheader("💡 Suggestions for Improvement")
                for idx, suggestion in enumerate(st.session_state.suggestions):
                    section = suggestion["section"]
                    text = suggestion["suggestion"]
                    accepted_key = f"accept_{idx}"

                    if st.checkbox(f"✅ Accept improvement for {section}: {text}", key=accepted_key):
                        if suggestion not in st.session_state.accepted:
                            st.session_state.accepted.append(suggestion)

                if st.session_state.accepted:
                    st.success("✅ Suggestions accepted.")

                    new_resume_content = st.session_state.resume_text + "\n\n# ✨ Improvements Applied:\n"
                    new_resume_content += "\n".join([
                        f"{imp['section']}: {imp['suggestion']}" for imp in st.session_state.accepted
                    ])

                    # Generate and download the improved resume PDF
                    pdf_bytes = generate_pdf_resume(new_resume_content, st.session_state.accepted)

                    st.download_button(
                        "⬇ Download Improved Resume (PDF)",
                        data=pdf_bytes,
                        file_name="improved_resume.pdf",
                        mime="application/pdf"
                    )
                else:
                    st.info("☑ Select improvements to generate your enhanced resume.")


def analyze_resume(resume_text):
    suggestions = []

    if "Objective" not in resume_text:
        suggestions.append({
            "section": "Objective",
            "suggestion": "Add a clear career objective at the top."
        })

    if "Skills" not in resume_text:
        suggestions.append({
            "section": "Skills",
            "suggestion": "Include a section that highlights your technical and soft skills."
        })

    if "Experience" not in resume_text:
        suggestions.append({
            "section": "Experience",
            "suggestion": "Add your work experience with role, company, and duration."
        })

    if not suggestions:
        suggestions.append({
            "section": "Overall",
            "suggestion": "Your resume looks good. Just double-check formatting and grammar."
        })

    return suggestions

# Dummy job database
JOB_DATABASE = [
    {"title": "Data Analyst", "city": "Lahore", "skills": ["Python", "SQL", "Excel"]},
    {"title": "Software Engineer", "city": "Karachi", "skills": ["Java", "Spring", "SQL"]},
    {"title": "AI Engineer", "city": "Islamabad", "skills": ["Python", "TensorFlow", "Machine Learning"]},
    {"title": "Web Developer", "city": "Lahore", "skills": ["HTML", "CSS", "JavaScript"]},
    {"title": "HR Assistant", "city": "Islamabad", "skills": ["Recruitment", "Communication"]},
]

# Extract text from uploaded resume (PDF or DOCX)
def extract_text_from_resume(uploaded_file):
    if uploaded_file.name.endswith(".pdf"):
        with fitz.open(stream=uploaded_file.read(), filetype="pdf") as doc:
            text = ""
            for page in doc:
                text += page.get_text()
        return text
    elif uploaded_file.name.endswith(".docx"):
        doc = Document(uploaded_file)
        return "\n".join([para.text for para in doc.paragraphs])
    else:
        return "Unsupported file type."

# Dummy job matcher
def match_jobs(resume_text):
    keywords = ["data", "python", "ai", "analysis"]
    return [job for job in JOB_DATABASE if any(k in resume_text.lower() for k in keywords)]