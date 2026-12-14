"""
LAYOUT AND CACHING
=====================
Organising a page that has more than one thing on it, and not re-fetching
slow data on every single rerun.
Run:  streamlit run 01_layout_and_caching.py
"""

import streamlit as st
import pandas as pd
import time

# --- 0. Page config - the very first Streamlit command, always -----------

st.set_page_config(page_title="Layout Demo")


# --- 1. Columns - side by side, not stacked -----------------------

left, right = st.columns(2)
left.metric("Online", 11)
right.metric("Offline", 1)


# --- 2. Sidebar - great for filters, keeps the main page clean ---------

st.sidebar.title("Filters")
region = st.sidebar.selectbox("Region", ["UK", "EU", "US"])


# --- 3. Tabs - grouping related views without a second page --------

tab1, tab2 = st.tabs(["Overview", "Details"])
tab1.write("Summary goes here.")
tab2.write("Detailed data goes here.")


# --- 4. Expander - hides detail until someone actually wants it ---------

with st.expander("Advanced options"):
    st.write("Extra settings that most people will not need to see.")


# --- 4b. A quick chart, straight from a DataFrame ---------------------
# No separate plotting library needed for something this simple.

chart_data = pd.DataFrame({"open_issues": [4, 1, 9]}, index=["repo-a", "repo-b", "repo-c"])
st.bar_chart(chart_data)


# --- 4c. Two widgets that look identical need a key -----------------------
# Streamlit tracks a widget by its type, label and position. Two identical
# st.button("Click me") calls crash with StreamlitDuplicateElementId - a
# unique key= (or a different label) tells them apart.

st.button("Click me", key="click_left")
st.button("Click me", key="click_right")


# --- 5. @st.cache_data - slow work runs ONCE, then reuses the result -----
# Every rerun would otherwise repeat this "slow" load - cache makes it fast
# after the first run. The cache clears automatically if the input changes.

@st.cache_data
def slow_load(n):
    time.sleep(1)     # pretend this is a real, slow operation
    return pd.DataFrame({"x": range(n)})

df = slow_load(5)     # slow the first time this specific n is used, instant after
st.dataframe(df)


# --- 6. Same idea, three fields ---------------------------------------------
# Sidebar filters, columns and cache already ran above - three domains reusing them.



env_col1, env_col2 = st.columns(2)                                                
env_col1.metric("CPU %", 42)
env_col2.metric("Disk %", 87)

st.button("Click me", key="click_right")
@st.cache_data
def slow_load(n):
    time.sleep(1)
    return pd.DataFrame({"x": range(n)})
st.subheader("Cached Data")
df_cached = slow_load(5)
st.write("This data loaded instantly after the first run.")
st.dataframe(df_cached)
