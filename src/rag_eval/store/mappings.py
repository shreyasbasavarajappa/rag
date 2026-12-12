INDEX_NAME = "chunks"


def build_index_body(dims: int) -> dict:
    return {
        "settings": {"index": {"knn": True}},
        "mappings": {
            "properties": {
                "content": {"type": "text"},
                "embedding": {
                    "type": "knn_vector",
                    "dimension": dims,
                    "method": {
                        "name": "hnsw",
                        "engine": "lucene",
                        "space_type": "cosinesimil",
                        "parameters": {"m": 16, "ef_construction": 100},
                    },
                },
                "document_id": {"type": "keyword"},
                "chunk_id": {"type": "keyword"},
                "source_path": {"type": "keyword"},
                "content_hash": {"type": "keyword"},
            }
        },
    }
