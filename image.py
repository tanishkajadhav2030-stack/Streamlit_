import streamlit as st

st.title("imgae viever")

image=st.file_uploader(
    "upload image",
    type=["png","jpeg","jng"]
)
if image:
    st.image(image)