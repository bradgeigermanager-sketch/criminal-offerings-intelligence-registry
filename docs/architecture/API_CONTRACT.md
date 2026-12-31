# Registry API and Service Boundary (Design Contract)

## Current state
No API or persistence service is implemented. This document defines a future boundary; it is not a claim that endpoints exist.

## Resource families
- observations
- offerings
- generalized offering types and taxonomy versions
- relationship assertions
- classification proposals
- review tasks and decisions
- evidence-reference metadata
- audit events
- anomaly reports

## Required behavior
- Authenticated requests with purpose and authority context.
- Server-side authorization on every read and write.
- Append-only version creation for accepted records.
- Explicit optimistic concurrency using an expected version.
- Idempotency keys for retryable create operations.
- Structured validation errors that identify field paths without leaking restricted values.
- Pagination and query limits; export permissions separately governed.
- Audit event emitted for creation, access to sensitive records, updates, review decisions, exports, and disposition.
- Evidence bytes remain in an approved evidence system; the registry stores controlled reference metadata only.
- Search results respect record-level authorization and field-level redaction.

## Suggested logical operations
- Create draft observation.
- Add or link one or more offering components.
- Propose a generalized type mapping.
- Create a relationship assertion with source/assessment attribution.
- Submit a record for triage.
- Assign review task.
- Record accept, return, reject, defer, or escalation decision.
- Append correction or superseding version.
- Resolve anomaly with rationale.
- Query taxonomy versions and change history.

## Explicitly prohibited behavior
- No public unauthenticated case-data endpoints.
- No person-level criminality, guilt, or risk scoring.
- No automated enforcement decisions.
- No inference of coordination, intent, identity, or causation from graph proximity or similarity.
- No endpoint that returns raw credentials, private keys, or sensitive evidence payloads.
- No bulk export without separate authorization, purpose logging, and audit.

## Security gates
Before implementation: threat model, privacy impact assessment, jurisdiction/authority review, access-control matrix, retention/disclosure rules, incident response plan, and security testing. Public static hosting is restricted to synthetic demo content.
