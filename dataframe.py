import streamlit as st
import pandas as pd

st.title("dataframe example")

data={
    "name":["rahul","amit","neha"],
    "age":[25,30,24]
}
df=pd.DataFrame(data)


st.dataframe(df)