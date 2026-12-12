from rag_eval.retrieval.vector import VectorRetriever

QUERIES = [
    "how do you make sure one customer can't see another customer's data",
    "what happens if someone needs emergency access to a different customer's account",
    "how long can an old and a new API key both work after rotation",
    "why would search results take a long time to come back",
    "what do we do when a Kafka broker needs maintenance",
]

if __name__ == "__main__":
    retriever = VectorRetriever()
    for query in QUERIES:
        hits = retriever.search(query, top_k=3)
        print(f"\nquery: {query!r}")
        for hit in hits:
            print(f"  {hit.score:.3f}  {hit.source_path}  {hit.content[:60]!r}")
