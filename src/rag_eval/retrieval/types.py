from dataclasses import dataclass
from typing import Any, Protocol


@dataclass
class SearchHit:
    chunk_id: str
    document_id: str
    content: str
    score: float
    source_path: str


class Retriever(Protocol):
    def search(
        self, query: str, top_k: int = 5, filters: dict[str, Any] | None = None
    ) -> list[SearchHit]: ...
