import hashlib
from pathlib import Path

from opensearchpy.helpers import bulk
from tqdm import tqdm

from rag_eval.ingestion.chunking import Chunk, chunk_document
from rag_eval.ingestion.loaders import load_documents
from rag_eval.llm.gemini import embed
from rag_eval.store.client import get_client
from rag_eval.store.mappings import INDEX_NAME


def content_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _fetch_existing_hashes(chunk_ids: list[str]) -> dict[str, str]:
    if not chunk_ids:
        return {}
    client = get_client()
    response = client.mget(index=INDEX_NAME, body={"ids": chunk_ids})
    return {
        doc["_id"]: doc["_source"]["content_hash"]
        for doc in response["docs"]
        if doc.get("found")
    }


async def ingest(root: Path, batch_size: int = 50) -> dict:
    documents = list(load_documents(root))
    chunks: list[Chunk] = []
    for document in documents:
        chunks.extend(chunk_document(document))

    existing_hashes = _fetch_existing_hashes([c.id for c in chunks])
    to_embed = [c for c in chunks if content_hash(c.content) != existing_hashes.get(c.id)]

    client = get_client()
    for i in tqdm(range(0, len(to_embed), batch_size), desc="embedding batches"):
        batch = to_embed[i : i + batch_size]
        vectors = await embed(
            [c.content for c in batch], task_type="RETRIEVAL_DOCUMENT", batch_size=batch_size
        )
        actions = [
            {
                "_index": INDEX_NAME,
                "_id": chunk.id,
                "_source": {
                    "content": chunk.content,
                    "embedding": vector.tolist(),
                    "document_id": chunk.document_id,
                    "chunk_id": chunk.id,
                    "source_path": chunk.metadata.get("source_path", ""),
                    "content_hash": content_hash(chunk.content),
                },
            }
            for chunk, vector in zip(batch, vectors)
        ]
        bulk(client, actions)

    return {
        "documents": len(documents),
        "chunks": len(chunks),
        "embedded": len(to_embed),
        "skipped": len(chunks) - len(to_embed),
    }
