# dashboards/resume_templates.py
import streamlit as st
from io import BytesIO
from reportlab.lib.pagesizes import LETTER
from reportlab.pdfgen import canvas

def generate_template_resume(user_info):
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=LETTER)
    width, height = LETTER

    y = height - 50
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y, user_info["name"])
    y -= 20

    c.setFont("Helvetica", 12)
    c.drawString(50, y, f"Email: {user_info['email']} | Phone: {user_info['phone']}")
    y -= 40

    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "Objective")
    y -= 20
    c.setFont("Helvetica", 12)
    c.drawString(50, y, user_info["objective"])
    y -= 40

    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "Skills")
    y -= 20
    c.setFont("Helvetica", 12)
    c.drawString(50, y, user_info["skills"])
    y -= 40

    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "Experience")
    y -= 20
    c.setFont("Helvetica", 12)
    c.drawString(50, y, user_info["experience"])
    y -= 40

    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "Education")
    y -= 20
    c.setFont("Helvetica", 12)
    c.drawString(50, y, user_info["education"])
    y -= 40

    if user_info.get("projects"):
        c.setFont("Helvetica-Bold", 14)
        c.drawString(50, y, "Projects")
        y -= 20
        c.setFont("Helvetica", 12)
        c.drawString(50, y, user_info["projects"])
        y -= 40

    c.showPage()
    c.save()
    buffer.seek(0)
    return buffer

def resume_template_section():
    st.title("📄 Resume Templates")

    template_choice = st.selectbox("Choose a Resume Template", ["Simple", "Modern", "Minimal"])

    with st.form("resume_form"):
        name = st.text_input("Full Name")
        email = st.text_input("Email")
        phone = st.text_input("Phone")
        objective = st.text_area("Objective")
        skills = st.text_area("Skills (comma-separated)")
        experience = st.text_area("Experience")
        education = st.text_area("Education")
        projects = st.text_area("Projects (optional)")
        submit = st.form_submit_button("📥 Generate Resume")

    if submit:
        user_info = {
            "name": name,
            "email": email,
            "phone": phone,
            "objective": objective,
            "skills": skills,
            "experience": experience,
            "education": education,
            "projects": projects
        }

        pdf_buffer = generate_template_resume(user_info)

        st.success("🎉 Resume generated successfully!")
        st.download_button(
            label="⬇ Download Your Resume (PDF)",
            data=pdf_buffer,
            file_name="resume.pdf",
            mime="application/pdf"
        )