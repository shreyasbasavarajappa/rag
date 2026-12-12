# Progress log — RAG_Eval

Newest entry at the top. Claude appends an entry at the end of every session (`/wrap`).

---

## 2026-12-12 — Phases 1–3 built end-to-end (indexing, hybrid search, RAG answers)

- **Built:** All of Week 0 (project skeleton with `uv`, `pydantic-settings` config + `.env`, `logging.py`, OpenSearch 3.10.0 in Docker + Dashboards) and Weeks 1–3 (S1.1–S1.5, S2.1–S2.5, S3.1–S3.3). Concretely: markdown loaders, structure-aware token-window chunking (`tiktoken`), a Gemini embeddings client (`gemini-embedding-001`, batched, retried, L2-normalized), the `knn_vector`/HNSW index mapping, an idempotent ingest pipeline (`content_hash` skips unchanged chunks on re-run), `LexicalRetriever`/`VectorRetriever`/`HybridRetriever` (OpenSearch normalization-processor pipeline, min-max + weighted arithmetic mean 0.3/0.7), a FastAPI `POST /search` (bm25/vector/hybrid modes) and `POST /ask` (context packing with a token budget, versioned prompt, citation mapping, grounded answers with refusal), plus a proper `tests/integration` split (`--run-integration` flag, module-scoped fixtures) alongside the fast unit suite. Pushed to `https://github.com/shreyasbasavarajappa/rag`. Ingested the 30-doc fictional "Northstar" observability-SaaS corpus (`data/raw/`) — 40 chunks.
- **Python learned:** `src/` layout & `uv`; `pydantic-settings` custom source precedence (`YamlConfigSettingsSource`, why init kwargs beat env vars by default and how to reorder); the `logging` hierarchy vs passing logger instances around; `typing.Protocol` (structural typing, closer to Go interfaces than Java's); dependency injection via constructor args for testability; `asyncio.run()` cannot nest inside a running event loop — worked around by keeping retriever/`ask()` methods sync wrappers that call `asyncio.run()` sequentially, and keeping FastAPI route handlers as plain `def` (not `async def`) so FastAPI offloads them to a thread pool; `tenacity` retry decorators; pytest custom CLI options (`pytest_addoption` must live in a *root* `conftest.py` to register before arg parsing) + `pytest_collection_modifyitems` to skip marked tests by default.
- **RAG learned:** the four-phase architecture and why eval closes the loop; config/prompt reproducibility; inverted indexes and why BM25 still wins on exact tokens (error codes, IDs) next to vector search; embedding task types (`RETRIEVAL_DOCUMENT` vs `RETRIEVAL_QUERY`) and why L2-normalizing makes dot product equal cosine similarity; HNSW's `m`/`ef_construction`/`ef_search` trade-offs and what quantization buys at scale; idempotent ingestion via content hashing; chunk-size precision/recall trade-off and "lost in the middle"; score normalization (min-max) and arithmetic-mean vs RRF fusion — empirically compared: both agreed on the top-2 results, but RRF's scores were flat (rank-only) while the pipeline's showed a steep drop-off (preserves magnitude); grounding, refusal behavior, and citation mapping from label back to real chunk id.
- **Open questions:** None blocking. Worth deciding later: whether to retrofit `LexicalRetriever` with the same constructor-injection pattern used in `VectorRetriever`/`HybridRetriever` for consistency; whether `embedding_model`/`answer_model` IDs need periodic re-checking against Gemini's model list (we hit one deprecated model, `gemini-2.5-flash`, mid-session — now on `gemini-3.5-flash-lite`).
- **Next step:** Optional Phase 3 items (S3.4 reranking, S3.5 streaming) if wanted, then Week 4 — Phase 4: eval framework (golden dataset, retrieval metrics, synthetic QA, LLM judge, runner/sweeps/reports). Note: `data/eval/eval_questions.json` already has a ready-made golden set to adapt for S4.1.

---

## 2026-12-12 — Planning

- **Built:** Nothing yet. Created CLAUDE.md, the learning plan and this log.
- **Python learned:** —
- **RAG learned:** —
- **Open questions:** Which documents go in `data/raw/` first? (Pick 20–50 docs you know well, so you can judge answers yourself.)
- **Next step:** Week 0, S0.1 — project skeleton with `uv`, folder structure and a first green test.
