from logger_config import logger
from glob import glob
from pathlib import Path
import os

from src.document_loader import load_pdf
from src.chunking import create_chunks
from src.vector_store import (
    reset_collection,
    store_chunks,
    search_chunks,
    replace_document,
    delete_document,
)
from src.generator import generate_answer


BASE_DIR = Path(__file__).resolve().parent
DOCUMENT_FOLDER = BASE_DIR / "data" / "documents"


def index_pdf(file_path, source=None):
    """Index one PDF without resetting the other documents."""

    file_path = Path(file_path)
    source = source or file_path.name

    if not source.lower().endswith(".pdf"):
        raise ValueError("Only PDF documents are supported.")

    document_text = load_pdf(str(file_path))

    if not document_text.strip():
        raise ValueError(
            f"No extractable text found in {source}."
        )

    chunks = create_chunks(document_text, source=source)

    if not chunks:
        raise ValueError(f"No usable chunks found in {source}.")

    # Replaces existing chunks for this filename.
    replace_document(source, chunks)

    return len(chunks)


def ingest_documents():
    """Rebuild the complete index from all PDFs in the folder."""

    pdf_files = sorted(DOCUMENT_FOLDER.glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError(
            "No PDF files found in data/documents/"
        )

    all_chunks = []
    processed_files = 0

    for file_path in pdf_files:
        source = file_path.name
        print(f"Processing: {source}")

        document_text = load_pdf(str(file_path))

        if not document_text.strip():
            print(f"Warning: No extractable text in {source}")
            continue

        chunks = create_chunks(document_text, source=source)
        all_chunks.extend(chunks)
        processed_files += 1

    if not all_chunks:
        raise ValueError("No usable document chunks found.")

    reset_collection()
    store_chunks(all_chunks)

    print(f"\nPDFs processed: {processed_files}")
    print(f"Chunks stored: {len(all_chunks)}")


def replace_pdf(file_path):
    """Replace an indexed PDF using its filename as its ID."""

    return index_pdf(file_path)


def delete_pdf(source):
    """Delete a PDF from both ChromaDB and local storage."""

    if Path(source).name != source:
        raise ValueError("Invalid document filename.")

    delete_document(source)

    pdf_path = DOCUMENT_FOLDER / source

    if pdf_path.exists():
        pdf_path.unlink()

    return True


def ask_question(query):
    """Retrieve relevant chunks and generate an answer."""

    logger.info("Received question: %s", query)

    try:
        retrieved_chunks = search_chunks(query, top_k=3)

        logger.info(
            "Retrieved %d relevant chunks.",
            len(retrieved_chunks)
        )

        if not retrieved_chunks:
            logger.warning("No relevant documents found.")
            return (
                "I couldn't find relevant information in "
                "the indexed documents.",
                []
            )

        context = "\n\n".join(
            chunk["text"] for chunk in retrieved_chunks
        )

        prompt = f"""
You are a document question-answering assistant.

Answer using only the supplied context.
Find the passage that directly answers the question.
Do not invent facts or confuse different policies.
If the answer is absent, say:
"I don't know based on the provided documents."

Context:
{context}

Question:
{query}

Answer:
"""

        answer = generate_answer(prompt)

        logger.info("Question answered successfully.")

        return answer, retrieved_chunks

    except Exception:
        logger.exception("Error while answering question.")
        raise
    """Retrieve relevant chunks and generate an answer."""

    retrieved_chunks = search_chunks(query, top_k=3)

    print("\n--- RETRIEVED CHUNKS ---")

    for chunk in retrieved_chunks:
        print("\nSource:", chunk["source"])
        print("Text:", chunk["text"])
        print("Distance:", chunk["distance"])

    print("------------------------")

    if not retrieved_chunks:
        return (
            "I couldn't find relevant information in "
            "the indexed documents.",
            []
        )

    context = "\n\n".join(
        chunk["text"] for chunk in retrieved_chunks
    )

    prompt = f"""
You are a document question-answering assistant.

Answer using only the supplied context.
Find the passage that directly answers the question.
Do not invent facts or confuse different policies.
If the answer is absent, say:
"I don't know based on the provided documents."

Context:
{context}

Question:
{query}

Answer:
"""

    answer = generate_answer(prompt)

    return answer, retrieved_chunks


if __name__ == "__main__":
    print("Starting document ingestion...")
    ingest_documents()
