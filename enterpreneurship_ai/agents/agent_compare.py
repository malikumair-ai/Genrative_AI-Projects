from agents.base import build_chain
from rag_retriever import search_docs_by_books, format_docs

NAME = "Cross-Book Comparison Agent"
DESCRIPTION = "Compares viewpoints of different authors/books (e.g. Zero to One vs Blue Ocean)."

SYSTEM_PROMPT = """You are an analytical business strategist.
Compare the viewpoints of the different authors using the passages from each book.
Only compare books that actually appear in the passages; if a book has nothing relevant, say so.

Use this structure:
1. The question being compared
2. Each author's view (one short block per book, with the book name)
3. Similarities
4. Differences
5. Which approach fits which situation"""

chain = build_chain(SYSTEM_PROMPT, temperature=0.3)


def run(question: str) -> str:
    """Compare what each book says about the topic."""
    docs = search_docs_by_books(question, k_per_book=2)
    return chain.invoke({"context": format_docs(docs), "question": question})


if __name__ == "__main__":
    print(run("Compare Peter Thiel's monopoly idea with Blue Ocean's uncontested market"))
