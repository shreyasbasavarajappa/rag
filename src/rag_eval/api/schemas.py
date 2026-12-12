from typing import Literal

from pydantic import BaseModel


class SearchRequest(BaseModel):
    query: str
    mode: Literal["bm25", "vector", "hybrid"] = "hybrid"
    top_k: int = 5
    filters: dict[str, str] | None = None
    keyword_weight: float | None = None
    vector_weight: float | None = None


class HitResponse(BaseModel):
    chunk_id: str
    document_id: str
    content: str
    score: float
    source_path: str


class SearchResponse(BaseModel):
    hits: list[HitResponse]
    mode: str
    latency_ms: float
