
from src.generator import generate_answer

tests = [
    {
        "question": "How many days of annual leave are provided?",
        "context": (
            "Annual Leave Policy: All employees are "
            "entitled to 24 days of annual leave per year."
        )
    },
    {
        "question": "How often must employees change passwords?",
        "context": (
            "Password Policy: Employees must change "
            "their passwords every 90 days. Passwords "
            "must contain at least 12 characters."
        )
    }
]

for test in tests:
    prompt = f"""
Answer the question using only the context.

If the context contains the answer, state it directly.
If it does not, say you don't know.

Context: {test['context']}

Question: {test['question']}

Answer:
"""

    print("\nQuestion:", test["question"])
    print("Model answer:", generate_answer(prompt))
    print("-" * 50)
