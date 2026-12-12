from typing import Any

from rag_eval.retrieval.types import SearchHit
from rag_eval.store.client import get_client
from rag_eval.store.mappings import INDEX_NAME


class LexicalRetriever:
    def search(
        self, query: str, top_k: int = 5, filters: dict[str, Any] | None = None
    ) -> list[SearchHit]:
        client = get_client()
        body = {
            "size": top_k,
            "query": {
                "bool": {
                    "must": [{"match": {"content": query}}],
                    "filter": [{"term": {k: v}} for k, v in (filters or {}).items()],
                }
            },
        }
        response = client.search(index=INDEX_NAME, body=body)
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
