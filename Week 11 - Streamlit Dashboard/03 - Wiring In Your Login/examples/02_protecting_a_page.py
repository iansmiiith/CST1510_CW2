"""
PROTECTING A PAGE
====================
Everything below the login gate is invisible until session_state says
otherwise - the same idea a real multi-page app uses on every page.
Run:  streamlit run 02_protecting_a_page.py
"""

import streamlit as st

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


def require_login():
    """Stop the rest of the page from running unless logged in."""
    if not st.session_state.logged_in:
        st.warning("Please log in to see this page.")
        st.stop()     # <- everything after this line never runs


# --- 1. A fake login toggle, standing in for a real form -----------------
# In your project this becomes Topic 3's example 1 - a real bcrypt check.

if st.sidebar.button("Log in (demo)"):
    st.session_state.logged_in = True
if st.sidebar.button("Log out (demo)"):
    st.session_state.logged_in = False


# --- 2. The gate - nothing past this point renders for a logged-out user ---

require_login()

st.title("Protected Dashboard")
st.write("If you can see this, session_state.logged_in is True.")

def require_login():
    if not
    st.session_state.get("logged_in", False)
    st.warning("Please log in to see this page.")
    st.stop()
    require.login()
st.title("Protected Dashboard")
st.write("You can only see this if you are logged in.")
