from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

llm  = OpenAI(model= 'gpt-3.5-turbo', temperature=0.7, max_tokens=150)

llm.invoke("Hello, how are you today?")

result = llm.invoke("Hello, how are you today?")
print(result)