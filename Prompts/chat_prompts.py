from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model=ChatOpenAI(model='gpt-4')

chat_template=ChatPromptTemplate(
    [
        # ('system',"You are an helpful {domain} expert."),
        # MessagesPlaceholder(variable_name="chat_history"),
        # ('human','explain {topic} in simple terms.')

        ('system','You are a helpful customer support agent.'),
        MessagesPlaceholder(variable_name="chat_history"),
        ('human','{query}')
    ]
)



chat_history=[]

with open ('chat_history.txt') as f:
    chat_history.extend(f.readlines())

prompt=chat_template.invoke({
    'chat_history':chat_history,
    'query':'I want my refund.'
})


result=model.invoke(prompt)

print(result.content)