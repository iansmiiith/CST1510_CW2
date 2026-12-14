import time
import pandas as pd
import streamlit as st
st.set_page_config(page_title="Challenge 4", layout="wide")
st.title("topic 4 Challenge")
region = st.sidebar.selectbox("Select Region", ["UK", "EU", "US"])
@st.cache_data
def get_data(region):
    time.sleep(1)
    return pd.DataFrame({
        "Metric": ["Sales", "Users", "Errors"],
        "Value": [100, 250, 3]
    })
df = get_data(region)
left, right = st.columns([2, 1])
with left:
    st.subheader(f"Data for {region}")
    st.dataframe(df, hide_index=True)
with right:
    st.subheader("Headlines")
    st.metric("Total Sales", 100)
    st.metric("Active Users", 250)