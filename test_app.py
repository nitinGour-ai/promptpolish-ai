import streamlit as st

st.set_page_config(page_title="Test Application")

st.title("Hello Nitin!")

st.success("Streamlit is working successfully.")

st.write("Welcome to PromptPolish AI.")

name = st.text_input("Enter your name")

if st.button("Submit"):
    st.write("Welcome", name)