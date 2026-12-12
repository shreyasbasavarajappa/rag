import pytest

from rag_eval.ingestion.chunking import _ENCODING, chunk_document, chunk_text
from rag_eval.ingestion.loaders import Document


@pytest.mark.parametrize("chunk_size,overlap_ratio", [(50, 0.15), (30, 0.2)])
def test_chunk_text_overlap(chunk_size, overlap_ratio):
    text = "token " * (chunk_size * 4)
    chunks = chunk_text(text, chunk_size=chunk_size, overlap_ratio=overlap_ratio)
    overlap_size = int(chunk_size * overlap_ratio)

    assert len(chunks) > 1
    for first, second in zip(chunks, chunks[1:]):
        first_tokens = _ENCODING.encode(first)
        second_tokens = _ENCODING.encode(second)
        assert first_tokens[-overlap_size:] == second_tokens[:overlap_size]


@pytest.mark.parametrize(
    "content",
    [
        "## Summary\nSome body text here.\n\n## Impact\nMore body text here.\n",
        "## Root cause\nText about the cause.\n\n## Resolution\nText about the fix.\n\n## Follow-up\nText about next steps.\n",
    ],
)
def test_chunk_document_never_orphans_heading(content):
    document = Document(id="doc", source_path="doc.md", content=content)
    chunks = chunk_document(document, chunk_size=512, overlap_ratio=0.15)

    heading_chunks = [c for c in chunks if c.content.lstrip().startswith("#")]
    assert heading_chunks
    for chunk in heading_chunks:
        assert len(chunk.content.splitlines()) > 1
