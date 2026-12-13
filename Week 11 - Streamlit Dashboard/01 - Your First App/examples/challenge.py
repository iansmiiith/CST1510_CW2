import streamlit as st
st.title("Topic 1 Challenge")
user_input = st.text_input("Enter some text here:")
if "click_count" not in st.session_state:
    st.session_state.click_count = 0
if st.button("Click me to increase"):
    st.session_state.click_count += 1

st.write(f"You typed : **{user_input}**")
st.write(f"The button has been clicked **{st.session_state.click_count}** times.")