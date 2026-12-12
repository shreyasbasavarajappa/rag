# Runbook: Slow Log Queries
Document ID: NS-RUN-009
Version: 1.5
Last updated: 2026-11-12
Owner: Query On-call

Use this runbook when log search p95 latency exceeds 2 seconds for 10 consecutive minutes in a region.

1. Check the Query API dashboard and split latency by tenant, region, and query type.
2. Check OpenSearch cluster health, pending tasks, JVM pressure, CPU, disk watermarks, and search thread-pool rejections.
3. Check whether a recent deployment changed query construction or default time ranges.
4. Identify high-cardinality filters and broad time ranges. Do not disable tenant isolation or authorization filters to improve latency.
5. If one tenant is responsible for a disproportionate load, apply a tenant-scoped rate limit after confirming with the incident commander.
6. If the cluster is under disk pressure, contact Storage on-call before changing shard allocation or lifecycle settings.

Escalate to the Query Platform lead if p95 remains above 2 seconds after 20 minutes or if search errors exceed 1% for five minutes.

Do not run force-merge on a production index during an active latency incident. Record the incident ID, affected region, time window, and any mitigation in the incident channel.
