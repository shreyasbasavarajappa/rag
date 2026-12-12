import asyncio
from typing import Any

from rag_eval.llm.gemini import embed
from rag_eval.retrieval.types import SearchHit
from rag_eval.store.client import get_client
from rag_eval.store.mappings import INDEX_NAME


class VectorRetriever:
    def __init__(self, client=None, embed_fn=embed):
        self._client = client or get_client()
        self._embed_fn = embed_fn

    def search(
        self, query: str, top_k: int = 5, filters: dict[str, Any] | None = None
    ) -> list[SearchHit]:
        vectors = asyncio.run(self._embed_fn([query], task_type="RETRIEVAL_QUERY"))
        vector = vectors[0]

        knn_clause = {"vector": vector.tolist(), "k": top_k}
        if filters:
            knn_clause["filter"] = {
                "bool": {"filter": [{"term": {k: v}} for k, v in filters.items()]}
            }

        body = {"size": top_k, "query": {"knn": {"embedding": knn_clause}}}
        response = self._client.search(index=INDEX_NAME, body=body)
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
