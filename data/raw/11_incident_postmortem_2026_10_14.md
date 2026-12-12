# Incident Postmortem: Elevated Ingestion Lag
Document ID: NS-INC-2026-104
Version: 1.0
Incident date: 2026-10-14
Owner: Ingestion Team

## Summary
A Kafka broker maintenance operation caused consumer rebalancing and elevated telemetry processing lag in the eu-central region. Ingestion endpoints continued accepting most traffic, but dashboards displayed delayed data.

## Impact
Approximately 18% of tenants in eu-central experienced telemetry freshness delays. No confirmed data loss was found. The maximum observed lag was 17 minutes.

## Root cause
A maintenance procedure restarted two brokers in close succession. Consumer groups entered repeated rebalances because the maintenance sequence exceeded the tested disruption budget.

## Resolution
The on-call team paused further broker restarts, increased consumer capacity, and allowed lag to drain. Normal freshness returned after 42 minutes.

## Follow-up actions
- Enforce a one-broker-at-a-time maintenance policy.
- Add a consumer rebalance alert.
- Include telemetry freshness in the regional status dashboard.
- Test broker maintenance with production-like traffic in staging.

The incident did not affect the us-east region. The incident commander was the Ingestion Engineering manager.
