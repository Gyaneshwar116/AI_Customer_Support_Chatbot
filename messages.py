from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model=os.getenv("Model"), api_key=os.getenv("Groq_api"))

messages=[
    SystemMessage(content='You are a Groq AI Assistant'),
    HumanMessage(content='Tell me about Langchain')
]

res=model.invoke(messages)

messages.append(AIMessage(content=res.content))

print(messages)


#How it gonna help when we need a system message and human messagw and ai message info 
#maninly it helps in chatbot kind lets implement