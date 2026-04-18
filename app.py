# app.py
import streamlit as st
from components.header import render_header
from components.login import render_login
from dashboards.user_dashboard import user_dashboard
from dashboards.hr_dashboard import hr_dashboard
from dashboards.admin_dashboard import admin_dashboard

st.set_page_config(page_title="AI Resume Screener", layout="wide")

# Gradient background CSS
custom_css = """
<style>
/* Background: Soft skin-tone */
body {
    background: linear-gradient(to bottom right, #fcefe3, #f8e6d3, #f9dccc, #f6d1ba); /* warm skin gradient */
    background-attachment: fixed;
}

/* Transparent main wrapper */
.stApp {
    background: transparent;
}

/* Sidebar styling: Olive green */
[data-testid="stSidebar"] {
    background-color: #c3d9a5;  /* light olive green */
    border-top-right-radius: 20px;
    border-bottom-right-radius: 20px;
    padding: 20px;
    color: #1e2b10;
    box-shadow: 2px 0 10px rgba(0, 0, 0, 0.1);
}

/* Sidebar radio button labels */
section[data-testid="stSidebar"] label {
    color: #1e2b10 !important; /* dark olive text */
    font-weight: 500;
}

/* Sidebar headings like 'User Menu' */
section[data-testid="stSidebar"] .css-1aumxhk {
    color: #1e2b10 !important;
}

/* Radio button container */
.css-1vbd788 {
    background-color: #dceac1 !important;  /* lighter olive */
    border-radius: 10px;
    padding: 6px;
    margin-bottom: 5px;
    transition: background-color 0.3s ease;
}

/* Hover effect */
.css-1vbd788:hover {
    background-color: #eaf3d6 !important;
}
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)




# Get query param
page = st.query_params.get("page", "home")

# Session check
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# Login screen
if not st.session_state.logged_in and page == "login":
    render_login()

# Main content
else:
    render_header()

    st.markdown("<h2 style='text-align: center; color: #004080;'>👋 Welcome to the AI Resume Screening Dashboard</h2>",
                unsafe_allow_html=True)

    st.markdown("""
        <div style='text-align: center; padding: 20px 0;'>
            <h2 style='color: #003366;'>Empower Your Resume. Elevate Your Career</h2>
            <p style='font-size: 16px; color: #333; max-width: 800px; margin: auto;'>
                This intelligent tool helps you upload your resume, improve it using AI, explore job matches,
                download resume templates, and much more. Use the sidebar to explore features.
            </p>
        </div>
    """, unsafe_allow_html=True)

    if not st.session_state.logged_in:
        if page == "home":
            st.title("🏠 Redefine Your Resume, Redesign Your Future")
            st.write("Click login to get started.")
        elif page == "support":
            st.title("💬 Support")
            st.write("How can we help you?")
        elif page == "gallery":
            st.title("📸 Gallery")
            st.write("Showcasing our features.")
    else:
        role = st.session_state.get("role", "user")

        if role == "user":
            selected = st.sidebar.radio("📌 User Menu", [
                "📤 Upload Resume", "🔔 Notifications", "🔍 Job Suggestions",
                "🛠 Improve Resume", "📋 Generate Resume", "📣 Feedback",
                "📋 Select Templates", "📚 Learning Resources"
            ])
            st.sidebar.button("🔓 Logout", on_click=lambda: st.session_state.clear())
            user_dashboard(selected)

        elif role == "hr":
            selected = st.sidebar.radio("📌 HR Menu", [
                "📥 Add Job Description", "📝 View Shortlisted Candidates",
                "📁 Upload Multiple Resumes", "📅 Schedule Interviews",
                "🔔 Notifications", "🏢 Edit Company Profile"
            ])
            st.sidebar.button("🔓 Logout", on_click=lambda: st.session_state.clear())
            hr_dashboard(selected)

        elif role == "admin":
            selected = st.sidebar.radio("📌 Admin Menu", [
                "📊 System Overview", "👥 View All Users", "🧑‍💼 View HR Accounts"
            ])
            st.sidebar.button("🔓 Logout", on_click=lambda: st.session_state.clear())
            admin_dashboard(selected)