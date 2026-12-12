# Release Notes — November 2026
Document ID: NS-REL-2026-11
Version: 1.0
Published: 2026-11-30
Owner: Product Engineering

This release includes:
- Cursor-based pagination for the Log Search API.
- A tenant-level dashboard for ingestion usage by signal.
- Configurable alert evaluation intervals.
- A new trace lookup view showing service and deployment attributes.
- Improved collector onboarding examples for Kubernetes.

The Log Search API cursor is valid for 15 minutes. Existing clients using offset pagination will continue to work during the deprecation period. Offset pagination is scheduled for removal no earlier than 2027-06-01; a final date will be announced in a later release note.

No changes were made to default retention values in this release.
