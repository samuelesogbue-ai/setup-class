import streamlit as st

st.title("Simple Streamlit App")

st.write("Welcome! This is a very simple app.")

name = st.text_input("What is your name?")

if st.button("Say Hello"):
    if name:
        st.success(f"Hello, {name}!")
        st.balloons()
    else:
        st.warning("Please enter your name.")
