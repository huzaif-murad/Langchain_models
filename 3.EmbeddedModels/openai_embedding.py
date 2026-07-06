from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding=OpenAIEmbeddings(model="text-embedding-3-small")
docs=[
    "who is huzaif",
    "who is hammad",
    "what is the capital of india"
]
result=embedding.embed_documents(docs)

print(str(result))