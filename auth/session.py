import streamlit as st


def login_user(user):
    st.session_state["logged_in"] = True
    st.session_state["user_id"] = user.id
    st.session_state["user_name"] = user.full_name
    st.session_state["user_email"] = user.email


def logout_user():
    st.session_state["logged_in"] = False
    st.session_state.pop("user_id", None)
    st.session_state.pop("user_name", None)
    st.session_state.pop("user_email", None)


def is_logged_in():
    return st.session_state.get("logged_in", False)