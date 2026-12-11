#Static prompt----imp
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import streamlit as st
import os

# Load environment variables
load_dotenv()

# title
#st.header("Grok AI Assistant")

st.title("Static Prompt Generator")

# Initialize Grok model
llm = ChatGroq(model=os.getenv("Model"),api_key=os.getenv("Groq_api"), temperature=0.7)

# Static system prompt
prompt = ChatPromptTemplate.from_messages([("system", """You are a helpful AI assistant.
    Instructions:
    1. Answer in simple English.
    2. Explain technical concepts step by step.
    3. Give practical examples.
    4. Keep answers clear and professional.
    5. If you don't know something, say so.
    """),
    ("human", "{question}")
])

# Create LangChain chain
chain = prompt | llm

# User input
question = st.text_input("Enter your question:", placeholder="Ask anything...")

# Generate response
if st.button("Generate Response"):
     if question.strip():
        try:
            with st.spinner("Grok is thinking..."):

                res = chain.invoke(question)

            #st.subheader("Grok's Response")
            st.write(res.content)

        except Exception as e:
            st.error(f"Error: {e}")

     else:
         st.warning("Please enter a question.")
