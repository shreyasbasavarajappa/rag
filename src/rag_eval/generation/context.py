from dataclasses import dataclass

from rag_eval.ingestion.chunking import count_tokens
from rag_eval.retrieval.types import SearchHit


@dataclass
class PackedContext:
    text: str
    chunk_ids: list[str]


def pack_context(hits: list[SearchHit], token_budget: int = 2000) -> PackedContext:
    """Dedupe hits by chunk_id, rank by score descending, and pack as many as fit
    within token_budget, labelling each included chunk [1], [2], ... in order."""
    seen: set[str] = set()
    deduped = []
    for hit in hits:
        if hit.chunk_id not in seen:
            seen.add(hit.chunk_id)
            deduped.append(hit)

    ranked = sorted(deduped, key=lambda hit: hit.score, reverse=True)

    parts: list[str] = []
    chunk_ids: list[str] = []
    used_tokens = 0
    for i, hit in enumerate(ranked, start=1):
        labelled = f"[{i}] {hit.content}"
        tokens = count_tokens(labelled)
        if used_tokens + tokens > token_budget:
            break
        parts.append(labelled)
        chunk_ids.append(hit.chunk_id)
        used_tokens += tokens

    return PackedContext(text="\n\n".join(parts), chunk_ids=chunk_ids)
