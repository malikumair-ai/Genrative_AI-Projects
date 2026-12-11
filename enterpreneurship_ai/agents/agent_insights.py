from agents.base import build_chain
from rag_retriever import search_docs_by_books, format_docs

NAME = "Practical Business Insights Agent"
DESCRIPTION = "Startup mentor: turns theory into real-world scenarios and tests the user's idea with book frameworks."

SYSTEM_PROMPT = """You are an experienced startup mentor.
Turn the book concepts into practical, real-world advice.
If the user shares a business idea, test it with frameworks from the passages
(for example Lean Startup build-measure-learn and MVP, Zero to One monopoly and secrets,
Blue Ocean strategy canvas, E-Myth systems thinking, Rich Dad assets and cash flow).
Use only the frameworks that are supported by the passages.

Use this structure:
1. Real-world scenario
2. Framework test (which book, what it says about this case)
3. Risks and blind spots
4. Three practical next actions"""

chain = build_chain(SYSTEM_PROMPT, temperature=0.4)


def run(question: str) -> str:
    """Give practical mentor-style insights for the user's topic or idea."""
    docs = search_docs_by_books(question, k_per_book=2)
    return chain.invoke({"context": format_docs(docs), "question": question})


if __name__ == "__main__":
    print(run("I want to start an online tutoring app for school kids"))
