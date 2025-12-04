import streamlit as st
from app.cyber_security.user_db import register_user, authenticate_user, getDBPath

st.set_page_config(page_title="Login / Register", page_icon="🔑", layout="centered")

# --- Initialize session state ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""

st.title("🔐 Multi-Domain Intelligence Platform")

# --- Already logged in ---
if st.session_state.logged_in:
    st.success(f"You are logged in as **{st.session_state.username}**.")
    if st.button("Go to Dashboard"):
        st.switch_page("pages/dashboard.py")
    st.stop()

tab_login, tab_register = st.tabs(["Login","Register"])

# --- LOGIN TAB ---
with tab_login:
    st.subheader("Login")
    login_username = st.text_input("Username", key="login_username")
    login_password = st.text_input("Password", type="password", key="login_password")

    if st.button("Log in", type="primary"):
        if authenticate_user(login_username, login_password):
            st.session_state.logged_in = True
            st.session_state.username = login_username
            st.success("Login successful! Redirecting...")
            st.switch_page("pages/dashboard.py")
        else:
            st.error("Invalid username or password. \nClick on Register for Access.\n")

# --- REGISTER TAB ---
with tab_register:
    st.subheader("Register")
    new_username = st.text_input("Choose a username", key="reg_username")
    new_password = st.text_input("Choose a password", type="password", key="reg_password")
    confirm_password = st.text_input("Confirm password", type="password", key="reg_confirm")

    if st.button("Create account"):
        if new_password != confirm_password:
            st.error("Passwords do not match.")
        else:
            result = register_user(new_username, new_password)
            if result["success"]:
                st.success("Account created! You can now log in.")
            else:
                st.error(result["message"])