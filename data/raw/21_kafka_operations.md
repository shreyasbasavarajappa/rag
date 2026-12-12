# Kafka Operations Guide
Document ID: NS-OPS-018
Version: 1.1
Last updated: 2026-10-05
Owner: Streaming Platform

Kafka is the durable event backbone between ingestion and stream processing. Topics are partitioned by a stable tenant-aware key to preserve ordering for related events while distributing load.

Consumer lag is measured as the difference between the latest topic offset and the consumer group's committed offset. Lag alone does not prove data loss. Correlate lag with event freshness, consumer errors, broker health, and dead-letter volume.

The standard operational response to rising lag is to identify the affected consumer group, check rebalance frequency, inspect processing latency, and verify downstream storage health. Increase consumer parallelism only after confirming partition count and downstream capacity.

Messages that repeatedly fail validation are routed to a dead-letter topic with the original payload, error code, and ingestion timestamp. Dead-letter topics have a 7-day retention period. Access is restricted because payloads may contain customer data.
