# Knowledge Chunking Guidelines
Document ID: NS-RAG-007
Version: 1.0
Last updated: 2026-11-15
Owner: Applied AI

The documentation ingestion pipeline uses structure-aware chunking. Headings are retained in chunk text so that a retrieved passage preserves its topic. Tables should be converted to readable text with column labels repeated where needed.

The target chunk size is 450–700 tokens, with 80 tokens of overlap for long prose sections. Short FAQs may remain as one chunk even when they are below the target size. Code blocks should not be split in the middle of a logical example.

Each chunk stores source document ID, source version, heading path, chunk ordinal, and content hash. The content hash supports deduplication and incremental re-indexing.

Do not treat the target size as a hard limit. Preserve semantic boundaries where possible, and avoid combining unrelated sections just to fill a chunk.
