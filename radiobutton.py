import streamlit as st

st.title("radio example")

gender=st.radio(
    "select gender",
    ["male","female","other"]
)

st.write("selected:",gender)