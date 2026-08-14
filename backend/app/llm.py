from langchain_groq import ChatGroq
from app.config import GROQ_API_KEY
from app.tools import ALL_TOOLS

def get_llm_with_tools(temperature: float = 0):
    llm = ChatGroq(model="llama-3.3-70b-versatile", api_key=GROQ_API_KEY, temperature=temperature)
    return llm.bind_tools(ALL_TOOLS)