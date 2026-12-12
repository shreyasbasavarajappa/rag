# Collector Troubleshooting FAQ
Document ID: NS-GUIDE-041
Version: 1.0
Last updated: 2026-11-09
Owner: Developer Experience

**Why are telemetry records missing?**
Check exporter endpoint, API key validity, collector queue saturation, memory limiter activity, and gateway 429 responses. Confirm that the collector is exporting to the correct region.

**Why are services grouped under unknown-service?**
The `service.name` resource attribute is missing. Add it in the SDK or collector resource processor.

**Why does the collector restart under load?**
Inspect memory usage and batch sizes. Ensure the memory limiter processor runs before batching and that queue sizes are appropriate for available memory.

**Can an application send directly to Northstar?**
It can, but the recommended production design is to send to a local OpenTelemetry Collector so buffering, batching, and resource enrichment are centrally managed.

**Where should API keys be stored?**
Use a secret manager or the platform's supported secret injection mechanism. Never commit keys to source control.
