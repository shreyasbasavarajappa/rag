from rag_eval.retrieval.lexical import LexicalRetriever

QUERIES = [
    "429 Too Many Requests",
    "Retry-After header",
    "NS-API-025",
    "NS-OPS-014",
    "NS-ARCH-001",
]

if __name__ == "__main__":
    retriever = LexicalRetriever()
    for query in QUERIES:
        hits = retriever.search(query, top_k=3)
        print(f"\nquery: {query!r}")
        for hit in hits:
            print(f"  {hit.score:.2f}  {hit.source_path}  {hit.content[:60]!r}")
