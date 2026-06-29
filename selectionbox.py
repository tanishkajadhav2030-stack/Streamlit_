import streamlit as st

st.title("selection example")

city= st.selectbox(
    "choose your city",
    ["mumbai","pune","nashik","delhi"]
)

st.write("selected city",city)