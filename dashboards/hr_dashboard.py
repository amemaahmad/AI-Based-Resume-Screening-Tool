import streamlit as st
import os
import shutil

# Global paths
uploaded_resume_folder = "uploaded_resumes"
company_profile_file = "company_profile.txt"
job_description_file = "job_description.txt"

# Create folders if they don't exist
os.makedirs(uploaded_resume_folder, exist_ok=True)

def rank_resumes_simulated(job_desc, resumes_folder):
    ranked = []

    for filename in os.listdir(resumes_folder):
        if filename.lower().endswith(('.pdf', '.docx', '.txt')):
            # Simulated scoring: more characters in filename = higher score
            score = len(filename)
            ranked.append((filename, score))

    ranked.sort(key=lambda x: x[1], reverse=True)
    return ranked

def hr_dashboard(option):
    st.title("👨‍💼 HR Dashboard")

    # Option 1: Upload Resumes and Job Description
    if option == "📁 Upload Multiple Resumes":
        st.header("Upload Resumes and Job Description")

        job_title = st.text_input("Job Title")
        job_description = st.text_area("Job Description")

        uploaded_files = st.file_uploader(
            "Upload Resumes (PDF, DOCX, TXT)",
            type=["pdf", "docx", "txt"],
            accept_multiple_files=True
        )

        if uploaded_files:
            for file in uploaded_files:
                save_path = os.path.join(uploaded_resume_folder, file.name)
                with open(save_path, "wb") as f:
                    f.write(file.getbuffer())
            st.success("Resumes uploaded successfully!")

        if st.button("Save Job Description"):
            if job_title and job_description:
                with open(job_description_file, "w", encoding="utf-8") as f:
                    f.write(f"{job_title}\n\n{job_description}")
                st.success("Job description saved!")
            else:
                st.warning("Please fill out both fields before saving.")

        # 🔥 Rank resumes inline
        if st.button("Rank Resumes"):
            if os.path.exists(job_description_file) and os.listdir(uploaded_resume_folder):
                with open(job_description_file, "r", encoding="utf-8") as f:
                    job_desc = f.read()

                st.subheader("📊 Resume Ranking Results:")
                ranked_resumes = rank_resumes_simulated(job_desc, uploaded_resume_folder)

                for idx, (file, score) in enumerate(ranked_resumes, 1):
                    st.markdown(f"{idx}. {file}** — Simulated Score: {score}")
            else:
                st.warning("Please make sure job description is saved and resumes are uploaded.")

    # Option 2: View Shortlisted Candidates
    elif option == "📝 View Shortlisted Candidates":
        st.header("Shortlisted Candidates")
        st.write("List of candidates will appear here after ranking resumes.")

    # Option 3: Schedule Interviews
    elif option == "📅 Schedule Interviews":
        st.header("Schedule Interviews")

        interview_date = st.date_input("Select Interview Date")
        interview_time = st.time_input("Select Interview Time")
        candidate_name = st.text_input("Candidate Name")
        meeting_link = st.text_input("Meeting Link")

        if st.button("Schedule Interview"):
            if candidate_name and meeting_link:
                with open("interview_schedule.txt", "a", encoding="utf-8") as f:
                    f.write(f"{candidate_name} - {interview_date} {interview_time} - {meeting_link}\n")
                st.success("Interview scheduled successfully!")
            else:
                st.warning("Please fill in all the fields to schedule an interview.")

    # Option 4: HR Notifications
    elif option == "🔔 Notifications":
        st.header("HR Notifications")
        st.info("New applicants received!")

    # Option 5: Edit Company Profile
    elif option == "🏢 Edit Company Profile":
        st.header("Edit Company Profile")

        company_name = st.text_input("Company Name")
        company_about = st.text_area("About the Company")

        if st.button("Save Company Profile"):
            if company_name and company_about:
                with open(company_profile_file, "w", encoding="utf-8") as f:
                    f.write(f"{company_name}\n\n{company_about}")
                st.success("Company profile updated successfully!")
            else:
                st.warning("Please fill in both fields to save profile.")

        if os.path.exists(company_profile_file):
            st.subheader("📄 Current Company Profile:")
            with open(company_profile_file, "r", encoding="utf-8") as f:
                st.code(f.read(), language="markdown")



# Refractor of the whole code :
#
# import streamlit as st
# import os
#
# UPLOADED_RESUME_FOLDER = "uploaded_resumes"
# COMPANY_PROFILE_FILE = "company_profile.txt"
# JOB_DESCRIPTION_FILE = "job_description.txt"
# INTERVIEW_SCHEDULE_FILE = "interview_schedule.txt"
#
# os.makedirs(UPLOADED_RESUME_FOLDER, exist_ok=True)
#
#
# def rank_resumes_simulated(job_desc, resumes_folder):
#     ranked_resumes = []
#
#     for filename in os.listdir(resumes_folder):
#         if filename.lower().endswith((".pdf", ".docx", ".txt")):
#             score = len(filename)
#             ranked_resumes.append((filename, score))
#
#     ranked_resumes.sort(key=lambda x: x[1], reverse=True)
#     return ranked_resumes
#
#
# def hr_dashboard(option):
#     st.title("👨‍💼 HR Dashboard")
#
#     if option == "📁 Upload Multiple Resumes":
#         st.header("Upload Resumes and Job Description")
#
#         job_title = st.text_input("Job Title")
#         job_description = st.text_area("Job Description")
#
#         uploaded_files = st.file_uploader(
#             "Upload Resumes (PDF, DOCX, TXT)",
#             type=["pdf", "docx", "txt"],
#             accept_multiple_files=True
#         )
#
#         if uploaded_files:
#             for file in uploaded_files:
#                 save_path = os.path.join(UPLOADED_RESUME_FOLDER, file.name)
#                 with open(save_path, "wb") as f:
#                     f.write(file.getbuffer())
#             st.success("Resumes uploaded successfully!")
#
#         if st.button("Save Job Description"):
#             if job_title and job_description:
#                 with open(JOB_DESCRIPTION_FILE, "w", encoding="utf-8") as f:
#                     f.write(f"{job_title}\n\n{job_description}")
#                 st.success("Job description saved!")
#             else:
#                 st.warning("Please fill out both fields before saving.")
#
#         if st.button("Rank Resumes"):
#             if os.path.exists(JOB_DESCRIPTION_FILE) and os.listdir(UPLOADED_RESUME_FOLDER):
#                 with open(JOB_DESCRIPTION_FILE, "r", encoding="utf-8") as f:
#                     job_desc = f.read()
#
#                 ranked_resumes = rank_resumes_simulated(
#                     job_desc, UPLOADED_RESUME_FOLDER
#                 )
#
#                 st.subheader("📊 Resume Ranking Results")
#                 for idx, (filename, score) in enumerate(ranked_resumes, start=1):
#                     st.markdown(
#                         f"**{idx}. {filename}** — Simulated Score: `{score}`"
#                     )
#             else:
#                 st.warning(
#                     "Please upload resumes and save the job description first."
#                 )
#
#     elif option == "📝 View Shortlisted Candidates":
#         st.header("Shortlisted Candidates")
#         st.info(
#             "Shortlisted candidates will appear here after ranking resumes."
#         )
#
#     elif option == "📅 Schedule Interviews":
#         st.header("Schedule Interviews")
#
#         interview_date = st.date_input("Interview Date")
#         interview_time = st.time_input("Interview Time")
#         candidate_name = st.text_input("Candidate Name")
#         meeting_link = st.text_input("Meeting Link")
#
#         if st.button("Schedule Interview"):
#             if candidate_name and meeting_link:
#                 with open(INTERVIEW_SCHEDULE_FILE, "a", encoding="utf-8") as f:
#                     f.write(
#                         f"{candidate_name} | {interview_date} "
#                         f"{interview_time} | {meeting_link}\n"
#                     )
#                 st.success("Interview scheduled successfully!")
#             else:
#                 st.warning("Please fill all fields before scheduling.")
#
#     elif option == "🔔 Notifications":
#         st.header("HR Notifications")
#         st.info("📨 New applicants received!")
#
#     elif option == "🏢 Edit Company Profile":
#         st.header("Edit Company Profile")
#
#         company_name = st.text_input("Company Name")
#         company_about = st.text_area("About the Company")
#
#         if st.button("Save Company Profile"):
#             if company_name and company_about:
#                 with open(
#                     COMPANY_PROFILE_FILE, "w", encoding="utf-8"
#                 ) as f:
#                     f.write(f"{company_name}\n\n{company_about}")
#                 st.success("Company profile updated successfully!")
#             else:
#                 st.warning("Please fill in both fields.")
#
#         if os.path.exists(COMPANY_PROFILE_FILE):
#             st.subheader("📄 Current Company Profile")
#             with open(COMPANY_PROFILE_FILE, "r", encoding="utf-8") as f:
#                 st.code(f.read(), language="markdown")
#
