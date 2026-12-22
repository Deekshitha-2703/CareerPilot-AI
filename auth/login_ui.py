import streamlit as st

from database.db import SessionLocal
from auth.login import authenticate_user
from auth.forgot_password_ui import show_forgot_password


def show_login():
    if "show_forgot_password" not in st.session_state:
        st.session_state["show_forgot_password"] = False

    st.title("Login to CareerPilot AI")

    email = st.text_input("Email",key="login_email")
    password = st.text_input(
        "Password",
        type="password",
        key="login_password"
    )

    if st.button("Login"):

        if not email or not password:
            st.error("Please enter your email and password.")
            return

        db = SessionLocal()

        try:
            user = authenticate_user(
                db=db,
                email=email,
                password=password
            )

            if user:
                st.success(f"Welcome, {user.full_name}! 🎉")

                # Store logged-in user information
                st.session_state["logged_in"] = True
                st.session_state["user_id"] = user.id
                st.session_state["user_name"] = user.full_name
                st.session_state["user_email"] = user.email

            else:
                st.error("Invalid email or password.")

        finally:
            db.close()
    st.divider()

    if st.button("Forgot Password?", key="forgot_password_button"):
        st.session_state["show_forgot_password"] = True

    if st.session_state.get("show_forgot_password", False):
        show_forgot_password()        