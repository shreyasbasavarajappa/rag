# Storage Cost Optimization
Document ID: NS-OPS-026
Version: 1.2
Last updated: 2026-10-22
Owner: FinOps

The largest controllable storage costs are replica count, retention duration, shard sizing, and ingestion volume. Teams should first validate whether the data is used before reducing retention.

Recommended practices:
- Use lifecycle policies to move eligible older log data to lower-cost storage.
- Keep hot shards within the platform's tested size range; the current guideline is 20–50 GiB per primary shard for typical log workloads.
- Review replica requirements before reducing replicas. Production query availability must not be traded away without an approved risk review.
- Apply tenant-level retention and volume controls rather than global reductions.
- Sample verbose debug logs at the application or collector layer when business and compliance requirements allow it.

Do not remove replicas during a live incident. Cost changes affecting regulated tenants require Data Governance approval.
