import asyncio
from typing import Any

from rag_eval.llm.gemini import embed
from rag_eval.retrieval.types import SearchHit
from rag_eval.store.client import get_client
from rag_eval.store.mappings import INDEX_NAME

PIPELINE_ID = "hybrid-search-pipeline"


def _put_pipeline(client, keyword_weight: float, vector_weight: float) -> None:
    client.search_pipeline.put(
        id=PIPELINE_ID,
        body={
            "description": "normalize and combine lexical + vector scores",
            "phase_results_processors": [
                {
                    "normalization-processor": {
                        "normalization": {"technique": "min_max"},
                        "combination": {
                            "technique": "arithmetic_mean",
                            "parameters": {"weights": [keyword_weight, vector_weight]},
                        },
                    }
                }
            ],
        },
    )


class HybridRetriever:
    def __init__(
        self,
        client=None,
        embed_fn=embed,
        keyword_weight: float = 0.3,
        vector_weight: float = 0.7,
    ):
        self._client = client or get_client()
        self._embed_fn = embed_fn
        self._keyword_weight = keyword_weight
        self._vector_weight = vector_weight
        _put_pipeline(self._client, keyword_weight, vector_weight)

    def search(
        self,
        query: str,
        top_k: int = 5,
        filters: dict[str, Any] | None = None,
        keyword_weight: float | None = None,
        vector_weight: float | None = None,
    ) -> list[SearchHit]:
        kw = keyword_weight if keyword_weight is not None else self._keyword_weight
        vw = vector_weight if vector_weight is not None else self._vector_weight
        if keyword_weight is not None or vector_weight is not None:
            _put_pipeline(self._client, kw, vw)

        vectors = asyncio.run(self._embed_fn([query], task_type="RETRIEVAL_QUERY"))
        vector = vectors[0]

        filter_clauses = [{"term": {k: v}} for k, v in (filters or {}).items()]
        knn_clause: dict[str, Any] = {"vector": vector.tolist(), "k": top_k}
        if filter_clauses:
            knn_clause["filter"] = {"bool": {"filter": filter_clauses}}

        lexical_clause: dict[str, Any] = {"match": {"content": query}}
        if filter_clauses:
            lexical_clause = {"bool": {"must": [lexical_clause], "filter": filter_clauses}}

        body = {
            "size": top_k,
            "query": {"hybrid": {"queries": [lexical_clause, {"knn": {"embedding": knn_clause}}]}},
        }
        response = self._client.search(
            index=INDEX_NAME, body=body, params={"search_pipeline": PIPELINE_ID}
        )
        return [
            SearchHit(
                chunk_id=hit["_id"],
                document_id=hit["_source"]["document_id"],
                content=hit["_source"]["content"],
                score=hit["_score"],
                source_path=hit["_source"]["source_path"],
            )
            for hit in response["hits"]["hits"]
        ]
