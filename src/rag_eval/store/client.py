from opensearchpy import OpenSearch
from rag_eval.core.config import get_settings

def get_client() -> OpenSearch:
    settings = get_settings()
    return OpenSearch(
        hosts=[{"host": settings.opensearch_host, "port": settings.opensearch_port}]
    )
