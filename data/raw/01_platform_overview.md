# Northstar Observability Platform — Overview
Document ID: NS-ARCH-001
Version: 1.2
Last updated: 2026-10-15
Owner: Platform Architecture

Northstar is a fictional multi-tenant observability SaaS used by software teams to investigate application and infrastructure problems. It ingests metrics, logs, and distributed traces, then provides dashboards, alerting, and cross-signal correlation.

The platform has five major services:
1. **Edge Gateway** authenticates tenants, applies rate limits, and accepts telemetry over OTLP/HTTP and OTLP/gRPC.
2. **Ingestion Router** validates envelopes and publishes normalized events to Kafka.
3. **Stream Processor** enriches events with service, environment, and deployment metadata.
4. **Storage services** persist metrics in Mimir-compatible storage, logs in OpenSearch, and traces in ClickHouse.
5. **Query API** provides tenant-scoped search and dashboard queries.

The control plane stores tenant configuration, API keys, retention policies, and alert definitions in PostgreSQL. Redis is used for short-lived rate-limit counters and selected query caches.

The default deployment is multi-region active-active for ingestion. Query traffic is routed to the tenant's preferred region. A tenant's data is not intentionally replicated across regions unless the tenant has enabled the optional disaster-recovery replication feature.

Northstar's primary service objectives are 99.95% monthly availability for the Query API and 99.9% for telemetry ingestion. These are service objectives, not contractual guarantees unless included in a customer's order form.
