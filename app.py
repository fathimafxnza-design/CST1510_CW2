import streamlit as st
import auth

st.set_page_config(
    page_title="CST1510 Coursework",
    page_icon="🔐",
    layout="centered"
)

st.title("Welcome to Our Application")
st.write("Please log in or create an account to continue.")
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if not st.session_state.logged_in:

    login_tab, register_tab = st.tabs(["Login", "Register"])

    with login_tab:
        st.subheader("Login")

        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")

            login_button = st.form_submit_button("Login")

            if login_button:
                success, message = auth.login_user(username, password)

                if success:
                    st.session_state.logged_in = True
                    st.session_state.username = username
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)

    with register_tab:
        st.subheader("Create an Account")

        with st.form("register_form"):
            new_username = st.text_input("Choose a Username")
            new_password = st.text_input("Choose a Password", type="password")

            register_button = st.form_submit_button("Register")

            if register_button:
                success, message = auth.register_user(
                    new_username, new_password
                )

                if success:
                    st.success(message)
                else:
                    st.error(message)

else:
    st.title(f"Welcome, {st.session_state.username}!")
    st.success("You are successfully logged in.")

    st.write("You can now access the application.")

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()