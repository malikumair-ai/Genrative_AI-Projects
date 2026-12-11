import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Always load the .env sitting in the project root, no matter where you run python from
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

TEXT_MODEL = os.getenv("GROQ_TEXT_MODEL", "openai/gpt-oss-20b")
VISION_MODEL = os.getenv("GROQ_VISION_MODEL", "qwen/qwen3.8-27b")


def get_llm(temperature: float = 0.7, model: str = None):
    """Create the Groq LLM. Default model: openai/gpt-oss-20b (text)."""
    api_key = (os.getenv("GROQ_API_KEY") or "").strip().strip('"').strip("'")
    if not api_key:
        raise ValueError("GROQ_API_KEY not found. Create a .env file (see .env.example).")

    return ChatGroq(
        groq_api_key=api_key,
        model_name=model or TEXT_MODEL,
        temperature=temperature,
        max_tokens=1024,
    )
