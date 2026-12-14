import pandas as pd
import streamlit as st
st.title("Topic 2 Challenge")
df = pd.DataFrame({
    "City": ["Leeds", "York", "Leeds", "York", "Manchester"],
    "Type": ["Router", "Switch", "Firewall", "Router", "Switch"],
    "Issues": [0, 2, 1, 0, 5]
})
type_options = ["All"] + list(df["Type"].unique())
chosen_type = st.selectbox("Filter by Device Type", type_options)
max_issues = int(df["Issues"].max())
chosen_max_issues = st.slider("Maximum Issues Allowed", 0, max_issues, max_issues)
filtered_df = 
filtered_df[filtered_df["Issues"] <= chosen_max_issues]
st.metric("Rows matching filters", len(filtered_df))
if not filtered_df.empty:
    st.dataframe(filtered_df)
else:
    st.warning("No devices match these criteria.")