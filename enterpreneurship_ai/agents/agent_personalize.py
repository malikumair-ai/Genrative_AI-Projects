from agents.base import build_chain
from rag_retriever import BOOK_TOPICS, detect_books, search_docs_multi, format_docs

NAME = "Personalized Learning Agent"
DESCRIPTION = "Curriculum designer: chapter summaries, revision notes, MCQs and practical exercises."

SYSTEM_PROMPT = """You are a curriculum designer.
Create learning material from the book passages for the topic the user asks about.
If the user asks for a specific format (summary, notes, MCQs, exercises), give only that.
Otherwise give all four parts.

Use this structure:
1. Summary (5-6 lines)
2. Revision notes (short bullets)
3. 5 MCQs with options A-D (put the answers at the very end)
4. 2 practical exercises the user can do this week
Rules:
- Use only ideas supported by the passages. Ignore copyright text, website links and lists of other books.
- Every MCQ must be answerable from the passages, and must end with a line: Source: book name, PDF page number.
- Avoid vague questions; each MCQ must have exactly one clearly correct option."""

chain = build_chain(SYSTEM_PROMPT, temperature=0.4)


def run(question: str) -> str:
    """Generate summaries, notes, MCQs and exercises for a topic."""
    books = detect_books(question)
    book = books[0] if len(books) == 1 else None

    # For a whole-book request, cover its core topics and skip front/back matter
    queries = [question]
    if book:
        queries += [f"{book} {t}" for t in BOOK_TOPICS[book]]
    docs = search_docs_multi(queries, k=3, book=book, core_only=bool(book))
    return chain.invoke({"context": format_docs(docs), "question": question})


if __name__ == "__main__":
    print(run("Make revision notes and MCQs on Blue Ocean Strategy"))
