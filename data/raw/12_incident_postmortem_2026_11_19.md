# Incident Postmortem: Query API Authentication Regression
Document ID: NS-INC-2026-119
Version: 1.0
Incident date: 2026-11-19
Owner: Query Platform

## Summary
A Query API release incorrectly cached an authorization decision without including the token key version in the cache key. Some requests using recently rotated keys received intermittent 401 responses.

## Impact
About 7% of API requests using rotated keys failed in the affected region for 11 minutes. There was no evidence of unauthorized access or cross-tenant data exposure.

## Root cause
The authorization cache key included tenant ID and API key ID but omitted key version. During key rotation, stale cache entries could be reused.

## Resolution
The team disabled the affected cache path, rolled back the release, and invalidated authorization cache entries.

## Follow-up actions
- Include key version in authorization cache keys.
- Add key-rotation integration tests.
- Add an alert for elevated 401 rates after key rotation.
- Require Security review for authorization cache changes.
