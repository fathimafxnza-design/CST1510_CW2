import streamlit as st

st.title("Ops Console")
st.write("Login.")

with st.form("register_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submitted = st.form_submit_button("Register")
    login_submitted = st.form_submit_button("Login")
    
if submitted:
    st.success(f"Registered {username}.")

if login_submitted:
    st.session_state.logged_in = True
    st.rerun()