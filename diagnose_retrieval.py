
from src.vector_store import search_chunks

questions = [
    "How many days of annual leave are provided?",
    "How often must employees change passwords?",
    "How many days of sick leave are employees entitled to?",
    "How long is maternity leave?",
]

for question in questions:
    print("\n" + "=" * 60)
    print("QUESTION:", question)

    results = search_chunks(
        question,
        top_k=7,
        max_distance=1.0
    )

    for result in results:
        print("\nSource:", result["source"])
        print("Distance:", round(result["distance"], 4))
        print("Text:", result["text"])
