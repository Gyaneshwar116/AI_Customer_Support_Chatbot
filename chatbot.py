from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
import os

load_dotenv()


model = ChatGroq(model=os.getenv("Model"), api_key=os.getenv("Groq_api"))

chat_history=[SystemMessage(content="It's an AI Chatbot")]

while True:
    user_input=input("You :")
    chat_history.append(HumanMessage(content=user_input))  #By this we can store our messages like a memory
    if user_input == 'exit':
        break
    res=model.invoke(chat_history) #instead of sending single message i will sned chat history
    chat_history.append(AIMessage(content=res.content)) #LLM answer also we storing in chat history
    print("AI :",res.content)

print(chat_history) #when we press exit we can see enire histroy if our chat

#Disadvantage of it--
#Chatbots do not automatically remember previous conversations... 
#unless memory or conversation-history functionality is implemented and lets store the memory
#We stored our messages ansd we can see the history but issues we need to identify when message was written AI and user
# For that we have lib