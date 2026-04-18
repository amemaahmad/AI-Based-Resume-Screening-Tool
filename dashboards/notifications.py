import streamlit as st

def show_notifications():
    st.title("🔔 Notifications")

    # Static notification list for now
    notifications = [
        "📢 System update scheduled for next week.",
        "🛠️ New features coming soon: Skill-based job matching and AI interview assistant.",
        "📩 Email-based notifications will be added in the future.",
        "👤 In future, personalized notifications will appear here based on your profile and activity.",
    ]

    for note in notifications:
        st.info(note)
