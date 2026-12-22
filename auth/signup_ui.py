import streamlit as st

from database.db import SessionLocal
from auth.signup import create_user


def show_signup():

    st.title("Create Your CareerPilot Account")

    full_name = st.text_input("Full Name",key="signup_full_name")
    email = st.text_input("Email",key="signup_email")
    password = st.text_input("Password", type="password",key="signup_password")
    confirm_password = st.text_input("Confirm Password",
        type="password",
        key="signup_confirm_password"
    )

    if st.button("Create Account"):

        if not full_name or not email or not password or not confirm_password:
            st.error("Please fill in all fields.")
            return

        if password != confirm_password:
            st.error("Passwords do not match.")
            return

        db = SessionLocal()

        try:
            user = create_user(
                db=db,
                full_name=full_name,
                email=email,
                password=password
            )

            if user:
                st.success("Account created successfully! 🎉")
                st.info("You can now log in.")
            else:
                st.error("An account with this email already exists.")

        finally:
            db.close()