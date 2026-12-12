# Northstar Product FAQ
Document ID: NS-PROD-FAQ-001
Version: 1.0
Last updated: 2026-11-11
Owner: Product Operations

**Does Northstar support metrics, logs, and traces?**
Yes. The platform ingests all three signal types.

**Can a tenant search another tenant's data?**
No. All data-plane queries are scoped to the authenticated tenant. Audited support workflows are the only exception and require just-in-time approval.

**Are alerts evaluated continuously?**
No. The default evaluation interval is one minute, although a rule can configure a longer interval.

**Does Northstar guarantee cross-region telemetry recovery for every tenant?**
No. Cross-region telemetry replication is an optional feature for Enterprise tenants.

**Can I immediately erase all backups when I delete a tenant?**
No. Backup snapshots follow a 35-day lifecycle. Deletion from active storage is asynchronous.

**Does Northstar support semantic search in production?**
The semantic search capability described in NS-SEARCH-011 is a prototype. It is not generally available as a production customer feature.
