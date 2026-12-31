# Architecture

## Logical layers
1. Intake experience: dynamic forms assembled from modular schemas.
2. Observation store: source observations and collection metadata.
3. Offering registry: individual product, service, opportunity, or package records.
4. Classification service: links offerings to versioned generalized types.
5. Relationship service: typed, evidence-supported links.
6. Evidence and provenance registry: source references, integrity metadata, custody events, and restrictions.
7. Review workflow: triage, enrichment, validation, correction, and disposition.
8. Search and analysis: authorized filtering, duplicate suggestions, trend analysis, and graph exploration.
9. Audit and governance: access events, change history, retention, disclosure, and policy controls.

## Cardinalities
- One observation may describe multiple offerings.
- One offering may be supported by many observations.
- One offering may have many classifications.
- One generalized type may be supported by many offerings.
- One package may contain multiple subordinate offerings.
- One entity may have different roles in different contexts.
- One relationship may cite multiple evidence items.

## Data separation
Keep original source content separate from normalized descriptions and analytical summaries. Prefer references to controlled evidence storage over duplicating sensitive source material.

## Web interface
Provide guided conditional intake, partial drafts, explicit missingness states, evidence references, human-reviewed suggestions, classification review, role-based search, redacted exports, and audit-history views.

## Technology posture
Remain technology-neutral initially. PostgreSQL with JSONB is a reasonable proposed baseline for flexible form extensions while keeping core entities and references relational. A graph projection may be generated from reviewed relationships but must not become an independent source of truth.