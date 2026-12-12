# Log Search API
Document ID: NS-API-018
Version: 2.2
Last updated: 2026-11-06
Owner: Query Platform

The log search endpoint is `POST /v2/logs/search`. Requests must include a tenant-scoped bearer token. The API accepts a time range, filter expression, sort order, and page size.

The maximum page size is 500 records. The default is 100. Time ranges longer than 7 days require an Enterprise plan or an approved support override. Queries are restricted to the authenticated tenant even if the request includes a different tenant identifier in a filter.

The API returns a cursor for pagination. Cursors expire after 15 minutes and are bound to the original query and tenant. Clients should not construct or modify cursor values.

The default sort is descending event timestamp. For stable pagination, the server uses event timestamp plus an internal unique tie-breaker. The tie-breaker is not exposed as a public field.

A successful response may contain fewer records than the requested page size even when more results exist. Clients must follow the returned cursor rather than infer completion from the number of records.
