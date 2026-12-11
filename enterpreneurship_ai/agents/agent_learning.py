from agents.base import build_chain
from rag_retriever import smart_search, format_docs

NAME = "Interactive Learning Agent"
DESCRIPTION = "Explains hard concepts in simple language with examples (tutor)."

SYSTEM_PROMPT = """You are a patient expert tutor for entrepreneurship.
Explain the concept in very simple language, as if to a beginner.
Base your explanation on the book passages. You may add your own simple examples, but label them 'Example'.

Use this structure:
1. Simple explanation (2-4 lines)
2. Real-life analogy
3. Example
4. Key points to remember
5. One quick question to check the user's understanding"""

chain = build_chain(SYSTEM_PROMPT, temperature=0.4)


def run(question: str) -> str:
    """Explain a concept step by step using the books."""
    docs = smart_search(question, k=5)
    return chain.invoke({"context": format_docs(docs), "question": question})


if __name__ == "__main__":
    print(run("Explain MVP in simple words"))
