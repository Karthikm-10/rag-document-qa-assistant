
import hashlib
from pathlib import Path

import chromadb

from src.embeddings import (
    create_embeddings,
    create_query_embedding
)


# Database configuration
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "chroma_db"

COLLECTION_NAME = "employee_policy"

client = chromadb.PersistentClient(
    path=str(DB_PATH)
)

print("ChromaDB location:", DB_PATH)


def get_collection():
    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )


collection = get_collection()


def reset_collection():
    """Delete and recreate the collection."""
    global collection

    try:
        client.delete_collection(
            name=COLLECTION_NAME
        )
    except Exception:
        pass

    collection = client.create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )

    print("Collection reset successfully!")

    return collection


def store_chunks(chunks):
    """Generate embeddings and store chunks exactly once."""

    if not chunks:
        raise ValueError("No document chunks to store.")

    documents = [
        chunk["text"] for chunk in chunks
    ]

    embeddings = create_embeddings(documents)

    metadatas = [
        {"source": chunk["source"]}
        for chunk in chunks
    ]

    ids = []

    for chunk in chunks:
        content = chunk["source"] + chunk["text"]

        chunk_id = hashlib.sha256(
            content.encode("utf-8")
        ).hexdigest()

        ids.append(chunk_id)

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print(f"Successfully stored {len(chunks)} chunks.")


def search_chunks(query, top_k=3, max_distance=0.35):
    """Retrieve relevant chunks using cosine distance."""

    collection = get_collection()

    total_chunks = collection.count()

    print("DEBUG: Chunks in collection:", total_chunks)

    if total_chunks == 0:
        return []

    query_embedding = create_query_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, total_chunks),
        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    retrieved_chunks = []

    for i in range(len(results["documents"][0])):

        distance = results["distances"][0][i]

        print(
            "Retrieved:",
            results["metadatas"][0][i]["source"],
            "| Distance:",
            round(distance, 4)
        )

        if distance <= max_distance:
            retrieved_chunks.append({
                "text": results["documents"][0][i],
                "source": results["metadatas"][0][i]["source"],
                "distance": distance
            })

    return retrieved_chunks


def get_all_chunks():
    """Return all stored documents and metadata."""

    return get_collection().get(
        include=["documents", "metadatas"]
    )


def get_collection_count():
    return get_collection().count()


def get_indexed_documents():
    data = get_collection().get(
        include=["metadatas"]
    )

    sources = {
        metadata["source"]
        for metadata in data["metadatas"]
        if metadata and "source" in metadata
    }

    return sorted(sources)


def delete_document(source):
    """Delete all chunks belonging to a PDF."""

    get_collection().delete(
        where={"source": source}
    )

    print(f"Deleted document: {source}")


def replace_document(source, chunks):
    """Replace an existing document's chunks."""

    if not chunks:
        raise ValueError(
            "The replacement document has no usable text."
        )

    if any(chunk["source"] != source for chunk in chunks):
        raise ValueError("Chunk source does not match document.")

    collection = get_collection()

    collection.delete(
        where={"source": source}
    )

    store_chunks(chunks)

    print(f"Successfully replaced: {source}")
