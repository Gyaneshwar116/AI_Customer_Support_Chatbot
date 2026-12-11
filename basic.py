from langchain_groq import ChatGroq
from dotenv import load_dotenv
import streamlit as st
import os

load_dotenv()

st.header("Basic Text generation without prompt")

user_input= st.text_input("Enter your topic")
#model=os.getenv("Model")

model = ChatGroq(model=os.getenv("Model"), api_key=os.getenv("Grok_api"))
if st.button("Summarize"):
    res=model.invoke(user_input)
    st.write(res.content)
