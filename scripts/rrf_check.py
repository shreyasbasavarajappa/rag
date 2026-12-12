from rag_eval.retrieval.hybrid import HybridRetriever
from rag_eval.retrieval.lexical import LexicalRetriever
from rag_eval.retrieval.vector import VectorRetriever


def rrf_combine(rankings: list[list[str]], k: int = 60) -> list[tuple[str, float]]:
    """rankings: a list of ranked id-lists (e.g. from lexical and vector search).
    Returns ids sorted by combined RRF score, descending."""
    scores: dict[str, float] = {}
    for ranking in rankings:
        for rank, chunk_id in enumerate(ranking):
            scores[chunk_id] = scores.get(chunk_id, 0.0) + 1 / (k + rank + 1)
    return sorted(scores.items(), key=lambda pair: pair[1], reverse=True)


if __name__ == "__main__":
    query = "NS-API-025 Retry-After header for rate limits"

    lexical_hits = LexicalRetriever().search(query, top_k=10)
    vector_hits = VectorRetriever().search(query, top_k=10)
    hybrid_hits = HybridRetriever().search(query, top_k=5)

    content_by_id = {h.chunk_id: h.content[:60] for h in lexical_hits + vector_hits}

    lexical_ranking = [h.chunk_id for h in lexical_hits]
    vector_ranking = [h.chunk_id for h in vector_hits]
    rrf_ranked = rrf_combine([lexical_ranking, vector_ranking])

    print("RRF top 5:")
    for chunk_id, score in rrf_ranked[:5]:
        print(f"  {score:.4f}  {chunk_id}  {content_by_id.get(chunk_id, '')!r}")

    print("\nHybrid pipeline top 5:")
    for hit in hybrid_hits:
        print(f"  {hit.score:.4f}  {hit.chunk_id}  {hit.content[:60]!r}")
