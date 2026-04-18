# dashboards/admin_dashboard.py

import streamlit as st
import json
import os
import plotly.express as px

USER_FILE = "data/users.json"

# ---------- UTILITY FUNCTIONS ----------

def load_users():
    if not os.path.exists(USER_FILE):
        return []
    with open(USER_FILE, "r") as f:
        return json.load(f)


def save_users(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f, indent=4)


def delete_user(username_to_delete):
    users = load_users()
    updated_users = [user for user in users if user["username"] != username_to_delete]
    save_users(updated_users)

# ---------- DASHBOARD MAIN FUNCTION ----------

def admin_dashboard(option):
    st.title("🛠 Admin Dashboard")

    if option == "📊 System Overview":
        st.header("📈 System Overview")

        users = load_users()
        total_users = len(users)
        total_admins = len([u for u in users if u["role"] == "admin"])
        total_hrs = len([u for u in users if u["role"] == "hr"])
        total_normal_users = len([u for u in users if u["role"] == "user"])

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("👥 Total Users", total_users)
        col2.metric("🧑‍💼 HR Accounts", total_hrs)
        col3.metric("👤 Normal Users", total_normal_users)
        col4.metric("🛡 Admins", total_admins)

        # Pie chart using Plotly
        role_counts = {
            "Admin": total_admins,
            "HR": total_hrs,
            "User": total_normal_users
        }

        fig = px.pie(
            names=list(role_counts.keys()),
            values=list(role_counts.values()),
            title="User Distribution by Role",
            color_discrete_sequence=px.colors.sequential.RdBu
        )
        st.plotly_chart(fig, use_container_width=True)

    elif option == "👥 View All Users":
        st.header("All Registered Users")
        users = load_users()

        if not users:
            st.info("No users registered yet.")
        else:
            for idx, user in enumerate(users):
                with st.expander(f"👤 {user['username']} - {user['role'].capitalize()}"):
                    st.write(f"*Name:* {user['name']}")
                    st.write(f"*Username:* {user['username']}")
                    st.write(f"*Role:* {user['role']}")

                    col1, col2 = st.columns(2)
                    with col1:
                        if st.button("🗑 Delete", key=f"del_{idx}"):
                            delete_user(user["username"])
                            st.success(f"User '{user['username']}' deleted.")
                            st.rerun()

        st.markdown("---")
        st.subheader("➕ Add New User")
        name = st.text_input("Full Name")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        role = st.selectbox("Role", ["user", "hr", "admin"])

        if st.button("✅ Add User"):
            if not all([name, username, password, role]):
                st.error("Please fill in all fields.")
            else:
                users = load_users()
                if any(u["username"] == username for u in users):
                    st.error("Username already exists.")
                else:
                    users.append({
                        "name": name,
                        "username": username,
                        "password": password,
                        "role": role
                    })
                    save_users(users)
                    st.success(f"User '{username}' added successfully! 🎉")
                    st.rerun()

    elif option == "🧑‍💼 View HR Accounts":
        st.header("HR Manager Accounts")
        users = load_users()
        hr_users = [u for u in users if u["role"] == "hr"]

        if not hr_users:
            st.info("No HR accounts found.")
        else:
            for user in hr_users:
                st.write(f"- {user['name']} ({user['username']})")