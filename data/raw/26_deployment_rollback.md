# Deployment and Rollback Procedure
Document ID: NS-OPS-040
Version: 1.0
Last updated: 2026-11-13
Owner: Release Engineering

Before a production deployment, confirm the change record, service owner approval, dashboard links, rollback artifact, and on-call coverage. Deploy to one canary region first and observe error rate, latency, saturation, and key business metrics for at least 15 minutes.

Proceed to the next region only if canary metrics remain within the service's release guardrails. Stop rollout if error rate increases by more than 0.5 percentage points from baseline or p95 latency increases by more than 30% for five consecutive minutes.

Rollback should use the last known-good immutable artifact. Do not rebuild an old commit during an incident. Database changes must be backward-compatible across the rollback window; destructive schema changes require a separate migration plan.

The incident commander may stop a rollout at any point. Record the deployment version and decision rationale in the change record.
