from langchain_openai import ChatOpenAI
from .config import OPENAI_API_KEY

def get_llm():
    return ChatOpenAI(
        model = "gpt-4.1",
        temperature=0.2,
        api_key=OPENAI_API_KEY
        
    )