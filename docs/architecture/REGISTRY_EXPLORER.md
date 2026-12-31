# Registry Explorer prototype

## Purpose
The static explorer demonstrates navigation among generalized offering types, specific synthetic offerings, observation references, relationship assertions, unresolved/disputed items, and taxonomy history.

## Views and semantics
- Category search and kind filter operate over a small, embedded synthetic dataset.
- Category detail shows definition, inclusion boundary, exclusions/near-neighbours, linked example offerings, filtered relationship assertions, and version notes.
- Assertion filters distinguish source claims, analyst assessments, narrowly scoped corroborated facts, and unresolved propositions.
- A separate unresolved/disputed panel keeps review work visible.

## Data limitations
The examples are deliberately fictional and non-operational. They are illustrative UI fixtures embedded in the page, not production registry records and not connected to the JSON schemas or a backend. The prototype does not establish schema conformance, referential integrity, access control, persistence, auditability, or legal findings. The page must never contain real investigative data or personal data.

## Required next engineering steps
1. Move fixtures into versioned JSON files and validate them against dedicated schemas.
2. Add schema-to-view adapters with explicit unknown/missingness rendering.
3. Add semantic tests for references, category lifecycle, relationship status, and contradiction preservation.
4. Add automated accessibility checks and manual keyboard/screen-reader review.
5. Replace the static dataset only after an authenticated, authorized, audited service is designed and independently reviewed.

## Review criteria
- Every relationship retains assertion class and status in all views.
- Category definitions show inclusion and exclusion boundaries.
- Disputed and unresolved assertions remain discoverable.
- No visual styling implies guilt, reliability, or legal conclusion beyond explicit data.
- Search and filters do not silently discard records or convert absence into negative evidence.
