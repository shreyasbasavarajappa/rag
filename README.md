# RAG_Eval

A RAG + evaluation platform, built in four phases as a learning project:

1. **Indexing** — load → chunk → embed (gemini-embedding-001, 768 dims) → bulk index into OpenSearch 3.x.
2. **Hybrid search API** — `POST /search` with BM25, vector and hybrid modes.
3. **RAG answers** — `POST /ask` with grounded answers, citations, and versioned prompts.
4. **Eval framework** — golden + synthetic datasets, retrieval metrics, LLM-judge metrics, saved runs.

Stack: Python 3.11+, `uv`, `pydantic-settings`, FastAPI, OpenSearch 3.x, Gemini.

See `docs/LEARNING_PLAN.md` for the session-by-session build plan and `docs/PROGRESS.md` for the running log.

## Setup

```bash
uv sync
docker compose up -d
uv run pytest
```
