import httpx

IN_SCOPE = [
    "What should a client do when it gets a 429 Too Many Requests response?",
    "How long can old and new API keys overlap during key rotation?",
    "What caused the Kafka broker maintenance incident in October 2026?",
    "What are the four data classification levels at Northstar?",
    "What is the default time limit for cross-tenant support access?",
]

OUT_OF_SCOPE = [
    "What is the capital of France?",
    "How do I bake a chocolate cake?",
    "What was Northstar's quarterly revenue last year?",
]

if __name__ == "__main__":
    for label, questions in [("IN-SCOPE", IN_SCOPE), ("OUT-OF-SCOPE", OUT_OF_SCOPE)]:
        print(f"\n===== {label} =====")
        for question in questions:
            resp = httpx.post("http://localhost:8000/ask", json={"question": question}, timeout=60)
            body = resp.json()
            print(f"\nQ: {question}")
            print(f"A: {body['answer']}")
            print(f"citations: {body['citations']}")
            print(f"chunks_used: {body['chunks_used']}")
            valid = all(c in body["chunks_used"] for c in body["citations"])
            print(f"citations valid (subset of chunks_used): {valid}")
