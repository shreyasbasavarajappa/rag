# Backup and Disaster Recovery
Document ID: NS-OPS-031
Version: 1.0
Last updated: 2026-10-30
Owner: Site Reliability Engineering

PostgreSQL control-plane backups run every 15 minutes, with daily full backups. The target recovery point objective (RPO) for control-plane metadata is 15 minutes and the target recovery time objective (RTO) is 2 hours.

Telemetry storage has different recovery characteristics by signal and region. The optional cross-region replication feature is available to Enterprise tenants. Without that feature, Northstar does not guarantee that telemetry written in one region is available in another region after a regional failure.

A disaster-recovery exercise must be performed twice per year. The exercise must record the measured RPO and RTO, restoration steps, owners, and gaps. Only the incident commander may declare a disaster-recovery event.
