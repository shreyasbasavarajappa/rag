# API Error Codes
Document ID: NS-API-025
Version: 1.0
Last updated: 2026-11-02
Owner: API Platform

Common responses:
- 400 Bad Request: malformed request or invalid filter syntax.
- 401 Unauthorized: missing, invalid, expired, or revoked credentials.
- 403 Forbidden: authenticated principal lacks permission for the requested operation.
- 404 Not Found: resource does not exist or is not visible within the caller's tenant scope.
- 429 Too Many Requests: tenant or API rate limit exceeded.
- 500 Internal Server Error: unexpected server-side failure.
- 503 Service Unavailable: service temporarily unable to accept or process the request.

Clients should retry 429 and selected 503 responses using exponential backoff with jitter and respect `Retry-After` when present. Do not blindly retry 400, 401, or 403 responses. For 401 after key rotation, verify that the client is using the new key and that its overlap window has not expired.
