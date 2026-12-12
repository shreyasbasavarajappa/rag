# Telemetry Ingestion Limits
Document ID: NS-OPS-014
Version: 2.0
Last updated: 2026-11-03
Owner: Ingestion Team

The standard tenant limits are:
- 20,000 metric samples per second sustained.
- 5,000 log events per second sustained.
- 2,000 spans per second sustained.
- A burst of up to 2x the sustained limit is permitted for 60 seconds.

Limits are enforced independently by signal type. A tenant that exceeds one signal's limit is not automatically throttled for the other two signals.

The Edge Gateway uses a token bucket per tenant and signal. When a tenant exceeds its budget, the gateway responds with HTTP 429 for OTLP/HTTP or an equivalent RESOURCE_EXHAUSTED status for OTLP/gRPC. Responses include a retry hint where supported.

Customers can request a temporary limit increase through Support. The request must include tenant ID, signal type, requested rate, expected duration, and business justification. The on-call engineer must confirm capacity with the Ingestion Team before applying the change.

Do not increase limits by changing global gateway settings. Limits must remain tenant-scoped.
