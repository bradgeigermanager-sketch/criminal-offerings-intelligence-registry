# Implementation Roadmap

## Phase 0 — Governance
Confirm user roles, legal authority, jurisdictions, privacy impact, retention, evidence-system boundaries, and controlled vocabularies.

## Phase 1 — Registry foundation
Implement observation, offering, entity, and source-reference records; partial drafts; explicit missingness; stable identifiers; version history; audit events; schema validation.

## Phase 2 — Modular intake (prototype delivered)
- [x] Five-step browser prototype for observation, specific offering, facilitation/impact, generalized category proposal, and review preview.
- [x] Machine-readable 12-module form definition.
- [x] Distinct observation, offering, and generalized-type proposal objects in the preview.
- [x] Synthetic-data warning and no network submission or browser persistence.
- [ ] Conditional rendering of all twelve modules from the JSON form definition.
- [ ] Server-side validation, authenticated draft saving, and review queues.

## Phase 3 — Classification and relationships
- [x] Human-review matching and classification specification.
- [x] Classification proposal schema.
- [ ] Versioned taxonomy lookup and candidate retrieval service.
- [ ] Typed relationship editor and evidence-linked graph projection.
- [ ] Reviewer workflows for accept, reject, defer, split, merge, and supersede.

## Phase 4 — Evidence and governance
Integrate controlled evidence references, authorization, audit, retention, redaction, and disclosure workflows. Complete privacy and security review before sensitive data is accepted.

## Phase 5 — Analysis
Add authorized search, trend analysis, taxonomy coverage, graph projections, quality benchmarks, and reproducible report provenance.

## Acceptance gates
No production use until legal/policy review, threat modeling, privacy review, access-control testing, evidence-handling validation, and user acceptance testing are complete. Public Pages must never contain real investigative or personal data.