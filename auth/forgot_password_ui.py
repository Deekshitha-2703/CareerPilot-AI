import streamlit as st

from database.db import SessionLocal
from auth.password_reset import (
    generate_reset_token,
    reset_password
)


def show_forgot_password():

    st.title("Forgot Password 🔑")

    email = st.text_input(
        "Enter your registered email",
        key="forgot_password_email"
    )

    if st.button(
        "Generate Reset Token",
        key="generate_reset_token"
    ):

        if not email:
            st.error("Please enter your email.")
            return

        db = SessionLocal()

        try:
            token = generate_reset_token(
                db=db,
                email=email
            )

            if token:

                st.session_state["reset_token"] = token
                st.session_state["reset_email"] = email

                st.success(
                    "Reset token generated successfully!"
                )

            else:
                st.error(
                    "No account found with this email."
                )

        finally:
            db.close()

    # Show reset password form after token generation
    if st.session_state.get("reset_token"):

        st.divider()

        st.subheader("Reset Your Password")

        st.info(
            "Development mode: enter the reset token generated above."
        )

        token = st.text_input(
            "Reset Token",
            key="reset_token_input"
        )

        new_password = st.text_input(
            "New Password",
            type="password",
            key="new_password"
        )

        confirm_password = st.text_input(
            "Confirm New Password",
            type="password",
            key="confirm_new_password"
        )

        if st.button(
            "Reset Password",
            key="reset_password_button"
        ):

            if not token or not new_password or not confirm_password:
                st.error("Please fill in all fields.")
                return

            if new_password != confirm_password:
                st.error("Passwords do not match.")
                return

            db = SessionLocal()

            try:

                success, message = reset_password(
                    db=db,
                    token=token,
                    new_password=new_password
                )

                if success:

                    st.success(message)

                    # Remove reset data from session
                    st.session_state.pop(
                        "reset_token",
                        None
                    )

                    st.session_state.pop(
                        "reset_email",
                        None
                    )

                else:
                    st.error(message)

            finally:
                db.close()