# Dyanamic Prompt
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import streamlit as st
import os

# Load environment variables
load_dotenv()

# Streamlit UI
st.title("Dynamic Prompt Generator")
#st.caption("Built using LangChain + Groq")

# Initialize LLM
model = ChatGroq(model=os.getenv("Model"), api_key=os.getenv("Groq_api"))

# User inputs
user_input = st.text_input("Enter your topic")

level = st.selectbox("Select explanation level", ["Beginner", "Intermediate", "Advanced"])

style = st.selectbox("Select output style", ["Simple Explanation", "Using Code", "Real-world Examples and images architecture"])

# Dynamic Prompt Template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI tutor. Explain concepts according to the user's selected level and style."),
    ("human", "Explain {user_input} at {level} level using {style}.")])

if user_input:
        #fill the place holders
        formatted_prompt = prompt.invoke({"user_input": user_input,
                                          "level": level,
                                          "style": style})
else:
        st.warning("Please enter a topic.")

# Generate response
if st.button("Generate"):
    
    res = model.invoke(formatted_prompt)

        #st.subheader("Generated Response")
    st.write(res.content)
    
