from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model=ChatOpenAI(model="gpt-4")

chat_history=[]


with open ('chat_history.txt') as f:
    chat_history.extend(f.readlines())

while True:

    user_input=input("You")
    chat_history.append
    if user_input=='exit':
        break



