import streamlit as st
st.title("Topic 3 Challenge")
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "users" not in st.session_state:
    st.session_state.users = {}
if st.session_state.logged_in:
    st.success(f"Welcome, {st.session_state.username}!")
    if st.button("Log out"):
        st.session_state.logged_in = False
        st.rerun()
    st.stop()
reg_tab, login_tab = st.tabs(["Register", "log in"])
with reg_tab:
    with st.form("register"):
        u = st.text_input("New Username")
        p = st.text_input("New Password", type="password")
        if st.form_submit_button("Register"):
            st.session_state.users[u] = p
            st.success("Account created! Now Log in.")
with login_tab:
    with st.form("login"):
        u = st.text_input("Username")
        p = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Log in")
    if submitted:
        if u in st.session_state.users and st.session_state.users[u] == p:
            st.session_state.logged_in = True
            st.session_state.username = u
            st.rerun()
        else:
            st.error("Invalid username or password")