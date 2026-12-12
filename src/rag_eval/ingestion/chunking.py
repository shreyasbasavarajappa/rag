import re
from dataclasses import dataclass, field

import tiktoken

from rag_eval.ingestion.loaders import Document

_ENCODING = tiktoken.get_encoding("cl100k_base")

_HEADING_RE = re.compile(r"^#{1,6} .+$", re.MULTILINE)


def count_tokens(text: str) -> int:
    return len(_ENCODING.encode(text))


def chunk_text(text: str, chunk_size: int = 512, overlap_ratio: float = 0.15) -> list[str]:
    """Chunk text into token windows of chunk_size tokens, stepping forward
    by chunk_size * (1 - overlap_ratio) tokens each time."""
    tokens = _ENCODING.encode(text)
    step = max(1, int(chunk_size * (1 - overlap_ratio)))

    chunks = []
    start = 0
    while start < len(tokens):
        end = min(start + chunk_size, len(tokens))
        chunks.append(_ENCODING.decode(tokens[start:end]))
        if end == len(tokens):
            break
        start += step
    return chunks


def _split_on_headings(text: str) -> list[str]:
    """Split text into sections, each starting at a markdown heading
    (except possibly the first, if there's content before any heading)."""
    heading_starts = [m.start() for m in _HEADING_RE.finditer(text)]
    if not heading_starts:
        return [text]

    bounds = heading_starts + [len(text)]
    sections = []
    if bounds[0] > 0:
        sections.append(text[: bounds[0]])
    for start, end in zip(bounds, bounds[1:]):
        sections.append(text[start:end])
    return [s for s in sections if s.strip()]


@dataclass
class Chunk:
    id: str
    document_id: str
    content: str
    metadata: dict = field(default_factory=dict)


def chunk_document(
    document: Document, chunk_size: int = 512, overlap_ratio: float = 0.15
) -> list[Chunk]:
    chunks = []
    for section in _split_on_headings(document.content):
        for piece in chunk_text(section, chunk_size=chunk_size, overlap_ratio=overlap_ratio):
            chunks.append(
                Chunk(
                    id=f"{document.id}_{len(chunks)}",
                    document_id=document.id,
                    content=piece,
                    metadata={"source_path": document.source_path},
                )
            )
    return chunks
