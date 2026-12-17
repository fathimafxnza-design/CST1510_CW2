
import streamlit as st

from app_model.db import connect_database
from app_model.users import register_user, login_user


# ---- Page configuration -----------------------------------------------------

st.set_page_config(
    page_title="CST1510 Coursework",
    page_icon="🔐",
    layout="centered"
)


# ---- Session state ----------------------------------------------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""


# ---- Application interface -------------------------------------------------

st.title("Welcome to Our Application")
st.write("Please log in or create an account to continue.")


if not st.session_state.logged_in:

    login_tab, register_tab = st.tabs(["Login", "Register"])

    # ---- Login --------------------------------------------------------------

    with login_tab:
        st.subheader("Login")

        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")

            login_button = st.form_submit_button("Login")

            if login_button:
                conn = connect_database()

                try:
                    success, message = login_user(
                        conn, username, password
                    )
                finally:
                    conn.close()

                if success:
                    st.session_state.logged_in = True
                    st.session_state.username = username.strip()
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)

    # ---- Registration -------------------------------------------------------

    with register_tab:
        st.subheader("Create an Account")

        with st.form("register_form"):
            new_username = st.text_input("Choose a Username")
            new_password = st.text_input(
                "Choose a Password",
                type="password"
            )

            register_button = st.form_submit_button("Register")

            if register_button:
                conn = connect_database()

                try:
                    success, message = register_user(
                        conn, new_username, new_password
                    )
                finally:
                    conn.close()

                if success:
                    st.success(message)
                else:
                    st.error(message)


# ---- Logged-in dashboard ---------------------------------------------------

else:
    st.title(f"Welcome, {st.session_state.username}!")

    st.success("You are successfully logged in.")

    st.write("You can now access the application.")

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()
