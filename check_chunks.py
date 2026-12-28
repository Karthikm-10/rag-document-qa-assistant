
from src.vector_store import get_all_chunks

data = get_all_chunks()

print("Total chunks:", len(data["documents"]))

for i, document in enumerate(data["documents"]):
    print(f"\n--- CHUNK {i + 1} ---")
    print("Source:", data["metadatas"][i]["source"])
    print("Content:", document)
