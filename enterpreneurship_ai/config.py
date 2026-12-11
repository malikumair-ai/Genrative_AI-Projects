import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Absolute paths so scripts work from any folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CHROMA_PERSIST_DIR = os.path.join(BASE_DIR, "chroma_db")
PDF_DIR = os.path.join(BASE_DIR, "pdfs")

# Single source of truth for the collection name
COLLECTION_NAME = "entrepreneurship_books"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Groq model name 
GROQ_MODEL = "openai/gpt-oss-120b"