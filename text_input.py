import streamlit as st

st.title("user input example")

name=st.text_input("enter your name")

if name:
    st.write(f"hello,{name}")