from rag_eval.retrieval.hybrid import HybridRetriever

if __name__ == "__main__":
    retriever = HybridRetriever()
    query = "NS-API-025 Retry-After header for rate limits"
    hits = retriever.search(query, top_k=5)
    for hit in hits:
        print(f"{hit.score:.3f}  {hit.source_path}  {hit.content[:60]!r}")
