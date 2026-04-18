# components/login.py
import streamlit as st

def render_login():
    st.markdown("""
        <style>
        .login-box {
            background-color: #f5f5ff;
            padding: 30px;
            border-radius: 12px;
            width: 400px;
            margin: 50px auto;
            box-shadow: 0px 0px 10px rgba(0,0,0,0.1);
        }
        </style>
        <div class="login-box">
    """, unsafe_allow_html=True)

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("🔐 Login"):
        if username == "tayyaba" and password == "123":
            st.session_state.logged_in = True
            st.session_state.role = "user"
            st.success("User login successful!")
            st.query_params.clear()
            st.rerun()

        elif username == "amema" and password == "123":
            st.session_state.logged_in = True
            st.session_state.role = "hr"
            st.success("HR login successful!")
            st.query_params.clear()
            st.rerun()

        elif username == "admin" and password == "123":
            st.session_state.logged_in = True
            st.session_state.role = "admin"
            st.success("Admin login successful!")
            st.query_params.clear()
            st.rerun()
        else:
            st.error("Invalid credentials.")

    if st.button("⬅️ Back to Home"):
        st.query_params.update({"page": "home"})
        st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)
