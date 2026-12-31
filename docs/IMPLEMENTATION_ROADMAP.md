# Implementation Roadmap

## Phase 0 — Governance
Confirm lawful purpose, authority, jurisdiction, roles, privacy impact, retention, disclosure, evidence-system boundaries, and approved vocabularies.

## Phase 1 — Registry foundation
- [x] Separate observation, specific offering, generalized type, relationship assertion, and assessment concepts.
- [x] Define partial drafts, explicit missingness, stable identifiers, versioning, and append-only review concepts.
- [x] Add initial JSON Schemas and CI schema checks.
- [ ] Implement authenticated storage, access controls, audit events, and referential integrity.

## Phase 2 — Modular intake
- [x] Five-step synthetic-data-only browser prototype.\n- [x] Static synthetic registry explorer with category search, offering links, assertion filters, unresolved items, and taxonomy history.
- [x] Machine-readable twelve-module intake definition.
- [x] Separate record objects in preview.
- [ ] Render all twelve modules dynamically from the form definition.
- [ ] Add conditional field logic, accessibility tests, server-side validation, and authorized draft saving.

## Phase 3 — Composite offerings and relationships
- [x] Component decomposition specification.
- [x] Relationship assertion schema and typed predicates.
- [x] Explicit source-claim versus analyst-assessment distinction.
- [ ] Implement relationship editor and graph projection.
- [ ] Add runtime self-link, endpoint, temporal, and authorization checks.

## Phase 4 — Taxonomy and classification
- [x] Broad offering-type seed vocabulary.
- [x] Taxonomy governance, boundary calibration, and change-log process.
- [x] Classification proposal schema and human-review specification.
- [ ] Implement versioned taxonomy browser, mapping history, candidate retrieval, and reviewer queue.
- [ ] Benchmark retrieval quality and taxonomy drift without person-level scoring.

## Phase 5 — Quality and governance
- [x] Lifecycle, review workflow, anomaly classes, quality rules, and API boundary specification.
- [x] CI validator for schema documents, JSON data, and listed manifest paths.
- [ ] Compare manifest to complete Git tree and detect unlisted files.
- [ ] Add positive/negative instance fixtures, transition tests, and privacy/access tests.
- [ ] Complete threat model, privacy review, and operational security validation.

## Phase 6 — Authorized analysis
Add permission-aware search, taxonomy coverage, aggregate trends, graph views, and reproducible reports. Keep public demo data synthetic. No automated person-level criminality or enforcement decisions.

## Acceptance gates
No production use until legal/policy review, threat modeling, privacy review, access-control testing, evidence-handling validation, and user acceptance testing are complete. Public Pages must never contain real investigative or personal data.