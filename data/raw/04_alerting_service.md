# Alerting Service
Document ID: NS-PROD-021
Version: 1.1
Last updated: 2026-10-28
Owner: Reliability Engineering

Alert rules evaluate metric queries on a one-minute schedule by default. A rule can specify a longer evaluation interval, a pending duration, labels, and notification destinations.

A notification is sent only after the condition remains true for the configured pending duration. For example, a rule with a five-minute pending duration must remain firing across the full five minutes before notification is dispatched.

Supported destinations are email, Slack webhook, and generic HTTPS webhook. PagerDuty integration is available only on Enterprise plans.

Alert delivery is at-least-once. A destination may receive a duplicate notification if the delivery acknowledgement is lost. Consumers should use the alert event ID for deduplication.

Silencing an alert suppresses notifications but does not stop rule evaluation or delete alert history. A silence can target a specific alert fingerprint, service, environment, or combination of labels.
