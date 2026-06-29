import streamlit as st
import pandas as pd

st.set_page_config(page_title="student management")

st.title("student management")

name=st.text_input("student name")
age=st.number_input("student age")

if"student" not in st.session_state:
    st.session_state.student=[]

if st.button("add student"):
        st.session_state.student.append({
            "name":name,
            "age":age
        })
        st.success("student added")

if st.session_state.student:
            df=pd.DataFrame(st.session_state.student)
            st.dataframe(df)