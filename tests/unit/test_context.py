import pytest

from rag_eval.generation.context import pack_context
from rag_eval.ingestion.chunking import count_tokens
from rag_eval.retrieval.types import SearchHit


def _hit(chunk_id: str, score: float, words: int) -> SearchHit:
    return SearchHit(
        chunk_id=chunk_id,
        document_id="doc",
        content="word " * words,
        score=score,
        source_path="doc.md",
    )


@pytest.mark.parametrize("token_budget", [50, 200])
def test_pack_context_never_exceeds_budget(token_budget):
    hits = [_hit(f"chunk_{i}", score=1.0 / (i + 1), words=30) for i in range(10)]

    packed = pack_context(hits, token_budget=token_budget)

    assert count_tokens(packed.text) <= token_budget


def test_pack_context_dedupes_and_ranks_by_score():
    hits = [
        _hit("a", score=0.5, words=5),
        _hit("b", score=0.9, words=5),
        _hit("a", score=0.5, words=5),  # duplicate chunk_id
    ]

    packed = pack_context(hits, token_budget=1000)

    assert packed.chunk_ids == ["b", "a"]
