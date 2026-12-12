import json

from rag_eval.core.config import get_settings
from rag_eval.store.client import get_client
from rag_eval.store.mappings import INDEX_NAME, build_index_body

if __name__ == "__main__":
    client = get_client()
    settings = get_settings()

    if client.indices.exists(index=INDEX_NAME):
        client.indices.delete(index=INDEX_NAME)

    client.indices.create(index=INDEX_NAME, body=build_index_body(settings.embedding_dims))

    mapping = client.indices.get_mapping(index=INDEX_NAME)
    print(json.dumps(mapping, indent=2))
