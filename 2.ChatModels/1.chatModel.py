from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model=ChatOpenAI(model="gpt-4o",temperature=0.3,max_completion_tokens=30)

result=model.invoke("write a 5 line peom on love")
print(result.content)