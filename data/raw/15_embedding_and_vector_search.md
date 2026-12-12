# Semantic Search and Embedding Pipeline
Document ID: NS-SEARCH-011
Version: 1.0
Last updated: 2026-11-08
Owner: Search Infrastructure

Northstar's semantic search prototype uses an E5-small-v2 embedding model. The model produces a 384-dimensional floating-point vector for each text chunk. A document split into 84 chunks therefore produces 84 vectors, not one vector with 84 dimensions.

The indexer sends the original floating-point vector to Elasticsearch. Elasticsearch can store a quantized representation for approximate nearest-neighbour search when the dense_vector mapping uses `index_options.type: int8_hnsw`. The application does not need to quantize the vector before sending it.

For 384 dimensions, the raw vector payload is 1,536 bytes in FP32 and 384 bytes in INT8, before graph, metadata, and storage overhead. Quantized vector search reduces the in-memory vector representation; it does not imply that total index disk usage falls by the same percentage.

The prototype uses cosine similarity. Evaluation compares approximate results with exact nearest-neighbour results and reports Recall@10 and NDCG@10. The initial acceptance target is Recall@10 of at least 0.97 on the fixed evaluation query set.
