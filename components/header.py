import streamlit as st

def render_header():
    st.markdown("""
        <style>
            .header-container {
                background-color:#a3b18a;
                padding: 15px;
                display: flex;
                justify-content: space-between;
                align-items: center;
                color: white;
                font-family: Arial, sans-serif;
                position: sticky;
                top: 0;
                z-index: 999;
                box-shadow: 0 4px 6px rgba(0,0,0,0.2);
            }
            .nav-buttons a {
                margin: 0 15px;
                color: white;
                text-decoration: none;
                font-weight: bold;
                padding: 8px 16px;
                border-radius: 8px;
                background-color: #1f1f1f;
                transition: background-color 0.3s;
            }
            .nav-buttons a:hover {
                background-color: #444;
            }
            .app-title {
                font-size: 24px;
                font-weight: bold;
            }
        </style>

        <div class="header-container">
            <div class="app-title">AI Resume Screener</div>
            <div class="nav-buttons">
                <a href="/?page=home">Home</a>
                <a href="/?page=support">Support</a>
                <a href="/?page=gallery">Gallery</a>
                <a href="/?page=login">Login</a>
            </div>
        </div>
    """, unsafe_allow_html=True)
