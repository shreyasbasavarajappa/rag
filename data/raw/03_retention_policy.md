# Data Retention Policy
Document ID: NS-POL-006
Version: 1.4
Last updated: 2026-09-20
Owner: Data Governance

Default retention:
- Metrics: 13 months.
- Logs: 30 days.
- Traces: 14 days.

Enterprise tenants may purchase extended retention. The configured retention value is stored per tenant and signal in the control plane. The tenant's configured value overrides the default only for the relevant signal.

Deletion is asynchronous. After a retention-policy change or tenant deletion request, background compaction and lifecycle jobs remove expired data. Search results may continue to include expired records for up to 24 hours after the deletion job begins.

Backups are encrypted and retained for 35 days. A deletion request does not immediately purge immutable backup snapshots; expired backup data ages out under the backup lifecycle policy.

Support agents must not promise immediate physical erasure. They should explain the asynchronous deletion window and, for regulated deletion requests, open a Data Governance ticket.
