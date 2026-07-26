from langchain_openai import OPENAIEmbeddings
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

OpenAIEmbeddings = OPENAIEmbeddings(model= 'text-embedding-ada-002' , dimensions=1536)

embedding = OpenAIEmbeddings.embed_query("Hello, how are you today?")

result = OpenAIEmbeddings.embed_query("Hello, how are you today?")
print(result)