from config import CHROMA_PERSIST_DIR, COLLECTION_NAME, EMBEDDING_MODEL
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

# Book names exactly as saved in ingest.py metadata
BOOK_NAMES = [
    "Zero to One",
    "The Lean Startup",
    "Rich Dad Poor Dad",
    "The E-Myth Revisited",
    "Blue Ocean Strategy",
]

# Words that help detect which book the user is talking about
BOOK_ALIASES = {
    "Zero to One": ["zero to one", "peter thiel", "thiel"],
    "The Lean Startup": ["lean startup", "eric ries"],
    "Rich Dad Poor Dad": ["rich dad", "kiyosaki"],
    "The E-Myth Revisited": ["e-myth", "emyth", "e myth", "gerber"],
    "Blue Ocean Strategy": ["blue ocean", "chan kim", "mauborgne"],
}

# Core topics per book, used to build good summaries and revision notes
BOOK_TOPICS = {
    "Zero to One": ["monopoly", "vertical vs horizontal progress", "secrets", "last mover advantage", "contrarian question"],
    "The Lean Startup": ["build-measure-learn loop", "minimum viable product", "validated learning", "pivot or persevere", "innovation accounting"],
    "Rich Dad Poor Dad": ["assets and liabilities", "financial literacy", "cash flow", "rich dad vs poor dad mindset"],
    "The E-Myth Revisited": ["entrepreneur manager technician", "franchise prototype", "systems", "working on your business not in it"],
    "Blue Ocean Strategy": ["red ocean vs blue ocean", "value innovation", "strategy canvas", "four actions framework eliminate reduce raise create"],
}

# Chunks containing these are usually copyright pages, links or ads
JUNK_WORDS = ("copyright", "isbn", "all rights reserved", "www.", "http")

# Same embedding model as ingest.py
print("🧠 Loading Embedding Model...")
embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

print("💾 Loading ChromaDB Vector Store...")
vectorstore = Chroma(
    persist_directory=CHROMA_PERSIST_DIR,
    embedding_function=embeddings,
    collection_name=COLLECTION_NAME,
)

# Stop early if the database is empty
count = vectorstore._collection.count()
print(f"✅ Chunks in DB: {count}")
if count == 0:
    raise RuntimeError("ChromaDB is empty. Run ingest.py first.")


def is_junk(doc) -> bool:
    """Detect front/back-matter chunks that carry no real book content."""
    text = doc.page_content.lower()
    return len(text.strip()) < 200 or any(w in text for w in JUNK_WORDS)


def in_core_pages(doc) -> bool:
    """Skip the first and last 6% of a book (front and back matter)."""
    page = doc.metadata.get("page")
    total = doc.metadata.get("total_pages")
    if page is None or not total:
        return True
    return 0.06 * total <= page <= 0.94 * total


def detect_books(query: str) -> list:
    """Return the books explicitly mentioned in the query."""
    q = query.lower()
    return [b for b, words in BOOK_ALIASES.items() if any(w in q for w in words)]


def search_docs(query: str, k: int = 4, book: str = None, core_only: bool = False) -> list:
    """Return the top-k useful chunks, optionally from a single book."""
    # Fetch extra chunks so we still have k after dropping junk
    kwargs = {"k": k * 4}
    if book:
        kwargs["filter"] = {"source_book": book}
    docs = vectorstore.similarity_search(query, **kwargs)
    docs = [d for d in docs if not is_junk(d) and (not core_only or in_core_pages(d))]
    return docs[:k]


def smart_search(query: str, k: int = 5) -> list:
    """Search one book if the query names exactly one, otherwise all books."""
    books = detect_books(query)
    return search_docs(query, k=k, book=books[0] if len(books) == 1 else None)


def search_docs_multi(queries: list, k: int = 5, book: str = None, core_only: bool = False) -> list:
    """Run several queries and merge the unique chunks."""
    seen, merged = set(), []
    for q in queries:
        for doc in search_docs(q, k=k, book=book, core_only=core_only):
            if doc.page_content not in seen:
                seen.add(doc.page_content)
                merged.append(doc)
    return merged


def search_docs_by_books(query: str, k_per_book: int = 2) -> list:
    """Return the top chunks from every book (used for cross-book agents)."""
    docs = []
    for book in BOOK_NAMES:
        docs.extend(search_docs(query, k=k_per_book, book=book))
    return docs


def format_docs(docs: list) -> str:
    """Turn chunks into one labeled context string for the LLM."""
    parts = []
    for i, doc in enumerate(docs):
        book = doc.metadata.get("source_book", "Unknown Book")
        # PyPDFLoader pages start at 0, so add 1 for the PDF page number
        page = doc.metadata.get("page", 0) + 1
        parts.append(f"--- Passage {i + 1}: {book} (PDF page {page}) ---\n{doc.page_content}")
    return "\n\n".join(parts)


def format_sources(docs: list) -> str:
    """Return a de-duplicated list of book and page references."""
    seen, lines = set(), []
    for doc in docs:
        book = doc.metadata.get("source_book", "Unknown Book")
        page = doc.metadata.get("page", 0) + 1
        if (book, page) not in seen:
            seen.add((book, page))
            lines.append(f"  - {book} (PDF page {page})")
    return "\n".join(lines)


def get_relevant_context(query: str, k: int = 4) -> str:
    """Return the top matching chunks as a formatted context string."""
    docs = search_docs(query, k=k)
    return format_docs(docs) if docs else "No relevant information found in the books."


if __name__ == "__main__":
    print("\n--- Running a quick test query ---")
    result = get_relevant_context("What is the Lean Startup methodology and MVP?")

    # Show only the first 1000 characters
    print(result[:1000] + "...")
