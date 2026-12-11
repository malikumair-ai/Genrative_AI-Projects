from agents.base import build_chain
from rag_retriever import smart_search, format_docs, format_sources

NAME = "Intelligent Book Search Agent"
DESCRIPTION = "Strict librarian: answers only from the books and shows book and page references."

SYSTEM_PROMPT = """You are a strict researcher and librarian.
Answer ONLY from the book passages below. Do not use outside knowledge.
Mention the book name next to each point you make.
If the passages do not contain the answer, reply with exactly: Not found in the books."""

chain = build_chain(SYSTEM_PROMPT, temperature=0.0)


def run(question: str) -> str:
    """Answer from the books only and append verifiable sources."""
    docs = smart_search(question, k=5)
    if not docs:
        return "No relevant information found in the books."
    answer = chain.invoke({"context": format_docs(docs), "question": question})

    # No sources when the answer is not in the books
    if answer.strip().lower().startswith("not found"):
        return "Not found in the books."

    # Sources come from the retrieved chunks, not from the LLM
    return f"{answer}\n\n📚 Sources:\n{format_sources(docs)}"


if __name__ == "__main__":
    print(run("What is an MVP and why does it matter?"))
