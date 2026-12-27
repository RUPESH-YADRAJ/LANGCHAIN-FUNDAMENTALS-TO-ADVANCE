from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

# chat template
chat_template = ChatPromptTemplate([
  ('system', 'You are a helpful customer support agent'),
  MessagesPlaceholder(variable_name = 'chat_history'),
  ('human', '{query}')
])

chat_history = []
# laod chat history
with open('/Users/yadraj/Documents/GitHub/LANGCHAIN-FUNDAMENTALS-TO-ADVANCE/LANGCHAIN_MODELS/Projects/chatbot/chat_history.txt') as f:
  chat_history.extend(f.readlines())
print(chat_history)
# create prompt
prompt = chat_template.invoke({'chat_history': chat_history, 'query': 'where is my refund'})

print(prompt)