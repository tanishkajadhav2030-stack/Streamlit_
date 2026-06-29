import streamlit as st

st.title("checkbox example")

python=st.checkbox("python")
java=st.checkbox("java")
sql=st.checkbox("sql")

skills=[]

if python:
    skills.append("python")

if java:
        skills.append("java")

if sql:
            skills.append("sql")
            st.write("skills:",skills)