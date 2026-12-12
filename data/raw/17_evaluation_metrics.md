# Search and RAG Evaluation Metrics
Document ID: NS-EVAL-003
Version: 1.1
Last updated: 2026-11-16
Owner: Applied AI

The evaluation pipeline reports retrieval and answer-generation metrics separately.

**Retrieval metrics**
- Recall@k: fraction of known relevant source chunks found in the top k retrieved chunks.
- Precision@k: fraction of the top k retrieved chunks that are relevant.
- MRR: reciprocal rank of the first relevant result, averaged across queries.
- NDCG@k: ranking quality that accounts for graded relevance and position.

**Answer metrics**
- Faithfulness: whether claims in the generated answer are supported by retrieved context.
- Answer relevance: whether the answer addresses the user's question.
- Context precision: proportion of retrieved context that is relevant.
- Context recall: proportion of required reference information present in retrieved context.

A high answer relevance score does not prove faithfulness. A model can produce a fluent and relevant answer using prior knowledge even when the retrieved context does not support it.

Every evaluation record should include the query, expected answer, relevant document IDs or chunk IDs, retrieved context, generated answer, model version, prompt version, and metric outputs. Human review is required for disputed or high-impact results.
