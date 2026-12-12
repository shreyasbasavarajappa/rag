# Data Classification
Document ID: NS-SEC-010
Version: 1.0
Last updated: 2026-09-12
Owner: Security Engineering

Northstar classifies data into four levels:
- Public: approved for unrestricted public distribution.
- Internal: routine operational information not intended for public release.
- Confidential: customer configuration, tenant metadata, and non-public business information.
- Restricted: credentials, authentication secrets, and highly sensitive customer content designated by contract.

API keys and signing secrets are Restricted. Tenant IDs and service configuration are Confidential. Aggregated product documentation without customer identifiers is generally Internal.

Restricted data must not be written to application logs. Confidential data must be access-controlled and encrypted in transit and at rest. Access to customer content for support purposes requires an approved workflow and audit record.

When classification is unclear, treat the data as the higher of the plausible classifications and ask Security for a determination.
