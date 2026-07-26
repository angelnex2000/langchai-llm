from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

model = ChatOpenAI(model= 'gpt-3.5-turbo', temperature=0.7, max_tokens=150)

model.invoke("Hello, how are you today?")

print(result.content)