# Hybrid Search Design
Document ID: NS-SEARCH-014
Version: 1.2
Last updated: 2026-11-14
Owner: Search Infrastructure

Hybrid search combines lexical retrieval (BM25) and semantic retrieval (dense-vector kNN). Each retriever returns a ranked list. The ranking service combines the lists using Reciprocal Rank Fusion (RRF).

For a document with rank r in a retriever, the RRF contribution is 1 / (k + r), where k is a smoothing constant configured by the ranking service. Scores from BM25 and cosine similarity are not directly added because they are on different scales.

The initial production design uses a candidate window of 100 from each retriever and returns 10 final results. Filters for tenant, product, and access scope must be applied consistently to both retrieval paths.

If one retriever returns no candidates, the other retriever's results can still be returned. RRF does not create semantic relevance; it combines the orderings supplied by the retrievers.
