import streamlit as st
import csv
from datetime import datetime
import os

def submit_feedback():
  st.markdown("## 📣 We value your feedback!")
  st.markdown("Please let us know your thoughts or suggestions to help us improve.")
  feedback_text = st.text_area("✍️ Enter your feedback here")

  if st.button("✅ Submit Feedback"):
    if feedback_text.strip() == "":
        st.warning("⚠️ Please write some feedback before submitting.")
        return

    # Ensure the 'data' folder exists
    os.makedirs("data", exist_ok=True)
    file_path = os.path.join("data", "feedback.csv")

    # Append feedback with timestamp to CSV
    with open(file_path, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), feedback_text])

    st.success("🎉 Thank you for your feedback!")
