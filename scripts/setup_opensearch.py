from rag_eval.store.client import get_client

if __name__ == "__main__":
    health = get_client().cluster.health()
    print("OpenSearch cluster health:", health)
