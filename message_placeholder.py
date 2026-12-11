from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder



# chat template
chat_template = ChatPromptTemplate([
    ('system','You are a customer support agent'), #system message
    MessagesPlaceholder(variable_name='chat_history'),  #it track past messages automatically   -refer eg-refund ploicy
    ('human','{query}') #human message
])


chat_history = []
# load chat history
with open('chat_history.txt') as f:
    chat_history.extend(f.readlines())  #we need to read lines ansd appened to chat_his from txt file

print(chat_history)

#create prompt

prompt=chat_template.invoke({'chat_history':chat_history, 'query' :'where is my refund'})

print(prompt)

