# OpenTelemetry Collector Setup
Document ID: NS-GUIDE-032
Version: 1.3
Last updated: 2026-11-10
Owner: Developer Experience

Recommended production setup uses the OpenTelemetry Collector Contrib distribution as an agent on each node or Kubernetes DaemonSet. Applications export OTLP to the local collector rather than directly to Northstar.

For OTLP/HTTP, use port 4318. For OTLP/gRPC, use port 4317. The collector should attach `tenant.id`, `deployment.environment`, and `service.name` resource attributes. `service.name` is mandatory; events without it are accepted but assigned to the `unknown-service` grouping.

Use a memory limiter before batching. A starting configuration is a 512 MiB limit, a batch timeout of five seconds, and a batch size of 8,192 telemetry items. Tune these values against workload size and collector memory.

The exporter endpoint is region-specific and is shown in the Northstar tenant console. Store the ingestion API key in a secret manager. Do not commit API keys to source control or place them in container image layers.

For Kubernetes, use a DaemonSet for node-level collection and a Deployment for centralized receivers that need access to cluster-wide Kubernetes metadata.
