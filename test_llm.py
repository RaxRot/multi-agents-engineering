from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")

response = llm.invoke("Hello! Are you ready?")

print(response.text)