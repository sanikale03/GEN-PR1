
import streamlit as st
st.title("My First Streamlit App")
st.subheader("Generative AI PR 1")
name = st.text_input("Enter your name")
if st.button("Submit"):
    st.success(f"Welcome {name}!")
