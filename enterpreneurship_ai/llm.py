from langchain_groq import ChatGroq
from config import GROQ_API_KEY, GROQ_MODEL


def get_llm(temperature: float = 0.3) -> ChatGroq:
    """Create the shared Groq chat model used by all agents."""
    return ChatGroq(
        api_key=GROQ_API_KEY,
        model=GROQ_MODEL,
        temperature=temperature,
    )