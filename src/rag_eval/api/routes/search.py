import time

from fastapi import APIRouter

from rag_eval.api.schemas import HitResponse, SearchRequest, SearchResponse
from rag_eval.retrieval.hybrid import HybridRetriever
from rag_eval.retrieval.lexical import LexicalRetriever
from rag_eval.retrieval.vector import VectorRetriever

router = APIRouter()

_lexical = LexicalRetriever()
_vector = VectorRetriever()
_hybrid = HybridRetriever()


@router.post("/search", response_model=SearchResponse)
def search(request: SearchRequest) -> SearchResponse:
    start = time.perf_counter()

    if request.mode == "bm25":
        hits = _lexical.search(request.query, top_k=request.top_k, filters=request.filters)
    elif request.mode == "vector":
        hits = _vector.search(request.query, top_k=request.top_k, filters=request.filters)
    else:
        hits = _hybrid.search(
            request.query,
            top_k=request.top_k,
            filters=request.filters,
            keyword_weight=request.keyword_weight,
            vector_weight=request.vector_weight,
        )

    latency_ms = (time.perf_counter() - start) * 1000
    return SearchResponse(
        hits=[HitResponse(**hit.__dict__) for hit in hits],
        mode=request.mode,
        latency_ms=latency_ms,
    )
