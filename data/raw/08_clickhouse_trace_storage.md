# Trace Storage Design
Document ID: NS-ARCH-017
Version: 1.0
Last updated: 2026-08-18
Owner: Storage Engineering

Northstar stores distributed traces in ClickHouse. The primary table is partitioned by event date and ordered by tenant ID, service name, and trace ID. This ordering supports common tenant-scoped trace lookups and service-level investigations.

Trace ingestion is append-oriented. Late-arriving spans are accepted for up to 72 hours after the event timestamp. Spans arriving later are placed in a delayed-data stream for inspection and are not included in normal trace search until replayed.

The trace query API retrieves a trace by trace ID and tenant ID. A trace ID alone is not sufficient authorization context. The API always applies the authenticated tenant filter.

Compression codecs are selected by column type and workload. Changing codecs requires a migration plan and representative benchmark; do not assume a codec change will improve every query.
