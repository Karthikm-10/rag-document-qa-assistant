
from sentence_transformers import util


def retrieve_relevant_chunks(query, chunks, model, top_k=2):

    # Step 1: Convert the user query into an embedding
    query_embedding = model.encode(query)

    # Step 2: Convert all document chunks into embeddings
    chunk_embeddings = model.encode(chunks)

    # Step 3: Calculate similarity between query and chunks
    similarities = util.cos_sim(
        query_embedding,
        chunk_embeddings
    )[0]

    # Step 4: Get the indexes of the top matching chunks
    top_results = similarities.argsort(
        descending=True
    )[:top_k]

    # Step 5: Return the matching chunks and their scores
    results = []

    for index in top_results:
        results.append({
            "chunk": chunks[index],
            "score": similarities[index].item()
        })

    return results
