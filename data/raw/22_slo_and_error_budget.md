# Service SLOs and Error Budgets
Document ID: NS-SRE-005
Version: 1.0
Last updated: 2026-10-25
Owner: Reliability Engineering

The Query API monthly availability SLO is 99.95%. The telemetry ingestion availability SLO is 99.9%. Availability is measured at the regional service boundary using successful eligible requests divided by total eligible requests.

Planned maintenance is excluded only when announced and performed within the published maintenance policy. Internal component health is not itself the SLO; customer-visible service behavior is measured.

When a service consumes more than 50% of its monthly error budget in the first half of the month, the service owner must review high-risk changes and publish a mitigation plan. When the budget is exhausted, non-emergency feature releases are paused pending review by the Reliability Council.

An SLO is an engineering objective. It should not be described as a contractual SLA unless a signed customer agreement explicitly says so.
