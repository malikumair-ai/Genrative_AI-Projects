import os
import shutil
from config import CHROMA_PERSIST_DIR, PDF_DIR, COLLECTION_NAME, EMBEDDING_MODEL
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

# Keyword in the file name -> book name (avoids long file names in code)
BOOKS = {
    "zero to one": "Zero to One",
    "lean startup": "The Lean Startup",
    "rich dad": "Rich Dad Poor Dad",
    "e-myth": "The E-Myth Revisited",
    "blue ocean": "Blue Ocean Strategy",
}


def find_pdf(keyword: str):
    """Return the first PDF whose name contains the keyword."""
    for name in os.listdir(PDF_DIR):
        if name.lower().endswith(".pdf") and keyword in name.lower():
            return os.path.join(PDF_DIR, name)
    return None


def ingest_data():
    print("Data Ingestion Start...")

    # Start fresh so old or duplicate collections do not stay behind
    if os.path.exists(CHROMA_PERSIST_DIR):
        shutil.rmtree(CHROMA_PERSIST_DIR)

    print("Embedding Model Loading...")
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

    all_docs = []
    for keyword, book_name in BOOKS.items():
        file_path = find_pdf(keyword)
        if not file_path:
            print(f"PDF not found for: {book_name}")
            continue

        print(f"Reading: {book_name}...")
        pages = PyPDFLoader(file_path).load()

        # Keep only pages that contain text
        pages = [p for p in pages if p.page_content.strip()]
        for page in pages:
            page.metadata["source_book"] = book_name
        all_docs.extend(pages)
        print(f"   {len(pages)} pages with text")

    print(f"Total {len(all_docs)} pages loaded.")
    if not all_docs:
        raise RuntimeError("No text found. Check the pdfs folder.")

    print("Text Chunking...")
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_documents(all_docs)
    print(f"Total {len(chunks)} chunks created.")

    print("Creating Chroma Vector Store...")
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_PERSIST_DIR,
        collection_name=COLLECTION_NAME,
    )

    # Confirm embeddings were stored
    print(f"Stored embeddings: {vectorstore._collection.count()}")
    print(f"Database Location: {CHROMA_PERSIST_DIR}")


if __name__ == "__main__":
    ingest_data()