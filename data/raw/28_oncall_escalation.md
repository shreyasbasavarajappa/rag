# On-call Escalation Policy
Document ID: NS-SRE-012
Version: 1.0
Last updated: 2026-10-29
Owner: Reliability Engineering

The primary on-call engineer acknowledges a page within 10 minutes. If there is no acknowledgement, the paging system escalates to the secondary on-call. If neither responds within another 10 minutes, the engineering manager on call is contacted.

For suspected security incidents, notify Security on-call immediately; do not wait for the standard escalation timer.

The incident commander coordinates mitigation and communications. Service owners provide technical investigation and recovery. Customer Support owns customer-facing status updates using facts approved by the incident commander.

Every SEV-1 and SEV-2 incident requires a written postmortem within five business days. The postmortem must focus on contributing system conditions and corrective actions, not individual blame.
