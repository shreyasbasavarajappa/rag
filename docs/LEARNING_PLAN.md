# Learning plan — RAG_Eval

Each session builds one piece of the platform, teaches one Python skill and one RAG concept, and ends with a test that proves it works.
Tick items as you finish them. Claude reads this file at the start of every session.

Pace: about 5 sessions a week, 60–90 minutes each. Week 0 is setup.

---

## Week 0 — Setup and Python foundations

- [x] **S0.1 Project skeleton**
  - Build: `uv init`, `pyproject.toml`, folder structure from the plan, `ruff` and `pytest` configured, first green test.
  - Python: virtual environments, `uv`, packages vs modules, `src/` layout, `__init__.py`, imports.
  - RAG: the four-phase architecture and the eval feedback loop.
  - Exercise: write `tests/unit/test_smoke.py` that imports `rag_eval` and passes.
- [x] **S0.2 Config and logging**
  - Build: `core/config.py` (pydantic-settings reading `config/settings.yaml` + `.env`), `core/logging.py`.
  - Python: classes, type hints, `pydantic` models vs dataclasses, environment variables, `logging`.
  - RAG: why every run must record its config (reproducible evals).
  - Exercise: a test that loads settings and overrides one value from an env var.
- [x] **S0.3 OpenSearch in Docker**
  - Build: `docker-compose.yml` (OpenSearch 3.x + Dashboards, security off), `store/client.py`.
  - Python: `opensearch-py` client, context managers (`with`), exceptions and `try/except`.
  - RAG: what an inverted index is and why BM25 still matters next to vectors.
  - Exercise: `scripts/setup_opensearch.py` prints cluster health.

## Week 1 — Phase 1: Indexing

- [x] **S1.1 Loaders**
  - Build: `ingestion/loaders.py` for Markdown, text and PDF files.
  - Python: `pathlib`, file I/O, `glob`, generators with `yield`, `@dataclass` for a `Document`.
  - RAG: documents vs chunks; keeping source metadata for citations later.
  - Exercise: load `data/raw/` and print document count and total characters.
- [ ] **S1.2 Chunking**
  - Build: `ingestion/chunking.py`: ~512-token chunks, 15% overlap, structure-aware (split on headings first).
  - Python: list slicing, comprehensions, `itertools`, counting tokens (`tiktoken` or a simple tokenizer).
  - RAG: chunk size vs precision/recall, overlap, structure-aware chunking.
  - Exercise: `pytest.mark.parametrize` tests for overlap and for never splitting a heading's first line.
- [ ] **S1.3 Embeddings client**
  - Build: `llm/gemini.py` `embed(texts, task_type)` with batching, retries and L2 normalization.
  - Python: `httpx` or the `google-genai` SDK, `async`/`await` basics, retries (`tenacity`), `numpy` for normalization.
  - RAG: embeddings, task types (RETRIEVAL_DOCUMENT vs RETRIEVAL_QUERY), cosine vs dot product, why normalize.
  - Exercise: embed 3 sentences and compute cosine similarity by hand with numpy.
- [ ] **S1.4 Index mapping**
  - Build: `store/mappings.py`: `text` (BM25), `knn_vector` (768, HNSW, cosine), metadata fields, `content_hash`.
  - Python: dictionaries as JSON, `json` module, constants and enums.
  - RAG: HNSW (`m`, `ef_construction`, `ef_search`), what quantization would change.
  - Exercise: create the index and read its mapping back.
- [ ] **S1.5 Ingest pipeline**
  - Build: `ingestion/pipeline.py` + `scripts/ingest.py`: load → chunk → embed in batches → bulk index; skip unchanged chunks via `content_hash`.
  - Python: `hashlib`, bulk helpers, progress bars (`tqdm`), a small CLI (`typer` or `argparse`).
  - RAG: idempotent ingestion, re-indexing cost, why hashing saves embedding spend.
  - Exercise: run ingest twice; the second run embeds 0 chunks. **Phase 1 done.**

## Week 2 — Phase 2: Hybrid search API

- [ ] **S2.1 Lexical search**
  - Build: `retrieval/lexical.py` (BM25 query with filters).
  - Python: `typing.Protocol` for a common `Retriever` interface (compare with Java interfaces).
  - RAG: BM25 scoring (term frequency, IDF, length normalization).
  - Exercise: 5 queries where BM25 wins (error codes, exact names).
- [ ] **S2.2 Vector search**
  - Build: `retrieval/vector.py` (k-NN query with metadata filters).
  - Python: dependency injection by passing clients in; testing with fakes.
  - RAG: approximate nearest neighbour, `k` vs `num_candidates`, pre- vs post-filtering.
  - Exercise: 5 queries where vector wins (paraphrases).
- [ ] **S2.3 Hybrid search**
  - Build: `retrieval/hybrid.py` with an OpenSearch search pipeline (min_max + arithmetic_mean, 0.3/0.7) and weight overrides.
  - Python: `functools`, keyword arguments, sensible defaults.
  - RAG: score normalization, min-max vs z-score, arithmetic mean vs RRF.
  - Exercise: implement RRF yourself in pure Python and compare its ranking with the pipeline's.
- [ ] **S2.4 FastAPI `/search`**
  - Build: `api/main.py`, `routes/search.py`: query, mode, top_k, filters, weights → hits, scores, metadata, latency.
  - Python: FastAPI, pydantic request/response models, `async` endpoints, `time.perf_counter`.
  - RAG: what a retrieval API should return so evals can use it.
  - Exercise: call all three modes with `curl` and with a pytest `TestClient` test.
- [ ] **S2.5 Integration tests**
  - Build: `tests/integration` against the Docker OpenSearch.
  - Python: pytest fixtures, scopes, `conftest.py`, markers to skip slow tests.
  - Exercise: all three modes and metadata filters pass. **Phase 2 done.**

## Week 3 — Phase 3: RAG answers

- [ ] **S3.1 Context packing**
  - Build: `generation/context.py`: pack top chunks into a token budget, labelled `[1]`, `[2]`…
  - Python: sorting with `key=`, `enumerate`, f-strings, string building.
  - RAG: context windows, "lost in the middle", ordering and deduplicating chunks.
  - Exercise: unit test that the budget is never exceeded.
- [ ] **S3.2 Versioned prompts**
  - Build: `generation/prompts.py`: answer only from context, cite sources, say "I don't know".
  - Python: templates, `Enum` for prompt versions, module-level constants.
  - RAG: grounding, refusal behaviour, why prompts need versions.
- [ ] **S3.3 `/ask` endpoint**
  - Build: `generation/rag.py` + `routes/ask.py`: answer, citations, chunks used, prompt version, models, latency.
  - Python: composing functions, error handling around external APIs, timeouts.
  - RAG: retrieval → generation flow, citation mapping.
  - Exercise: ask 5 in-scope and 3 out-of-scope questions; check citations point to real chunks.
- [ ] **S3.4 Reranking (optional)**
  - Build: `retrieval/rerank.py` with a cross-encoder or a Gemini rerank call.
  - Python: optional dependencies, feature flags in config.
  - RAG: bi-encoder vs cross-encoder, recall-then-precision.
- [ ] **S3.5 Streaming (optional)**
  - Build: SSE streaming for `/ask`.
  - Python: async generators, `StreamingResponse`.
  - RAG: time-to-first-token and why users feel it. **Phase 3 done.**

## Week 4 — Phase 4: Eval framework

- [ ] **S4.1 Golden dataset**
  - Build: `eval/datasets.py` + `data/eval/golden.jsonl`: 30–50 hand-labelled questions with relevant chunk IDs.
  - Python: JSON Lines, pydantic validation, reading/writing files safely.
  - RAG: what makes a good golden set (coverage, hard negatives, unanswerable questions).
- [ ] **S4.2 Retrieval metrics**
  - Build: `eval/metrics.py`: Recall@k, Precision@k, MRR, nDCG.
  - Python: pure functions, `math.log2`, property-style tests with hand-calculated examples.
  - RAG: what each metric rewards; nDCG worked out by hand.
  - Exercise: compute every metric by hand for one query, then make the code match.
- [ ] **S4.3 Synthetic QA**
  - Build: `eval/synthetic.py`: generate QA pairs from chunks with Gemini.
  - Python: `asyncio.gather` with a concurrency limit (`Semaphore`), rate-limit handling.
  - RAG: synthetic data bias, filtering low-quality pairs.
- [ ] **S4.4 LLM judge**
  - Build: judge metrics: faithfulness, answer relevance, correctness, citation accuracy (Gemini Pro).
  - Python: structured output parsing with pydantic, caching results by hash.
  - RAG: LLM-as-judge pitfalls (position bias, verbosity bias) and calibrating against human labels.
- [ ] **S4.5 Runner, sweeps and reports**
  - Build: `eval/runner.py`, `experiments.py`, `reports.py`, `scripts/run_eval.py`: save `results/<run_id>.json`, sweep weights / chunk size / top_k, compare runs, list failures.
  - Python: `itertools.product`, `uuid`, `pandas` for comparison tables, CLI options.
  - RAG: closing the loop — use results to change chunking, weights and prompts; telling real gains from noise.
  - Exercise: run a weight sweep and explain which setting wins and why. **Phase 4 done.**

---

## Stretch goals (after week 4)

- [ ] Add the eval to CI with a quality gate (fail if recall@5 drops more than 2 points).
- [ ] Compare a second embedding model and store both vectors (dual-embedding fallback).
- [ ] Agentic retrieval: a router that decides whether to search, with its own eval set.
