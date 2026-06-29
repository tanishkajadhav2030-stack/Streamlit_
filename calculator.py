import streamlit as st

st.title("addition of two numbers")

n1=st.number_input("enter first number")
n2=st.number_input("enter second number")

if st.button("add"):
    st.write("sum:",n1+n2)

