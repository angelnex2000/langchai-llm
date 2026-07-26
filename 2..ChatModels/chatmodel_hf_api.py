from langchai_huggingface import ChatHuggingFace , HuggingFaceHub

from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

llm = HuggingFaceHub(repo_id="google/flan-t5-xxl", model_kwargs={"temperature":0.7, "max_length":150})