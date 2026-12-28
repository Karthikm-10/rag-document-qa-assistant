
from sentence_transformers import SentenceTransformer

# Load the embedding model once
model = SentenceTransformer("all-MiniLM-L6-v2")


def create_embeddings(texts):
    """
    Convert a list of text strings into embeddings.
    """
    return model.encode(texts).tolist()


def create_query_embedding(query):
    """
    Convert a user question into an embedding.
    """
    return model.encode(query).tolist()
