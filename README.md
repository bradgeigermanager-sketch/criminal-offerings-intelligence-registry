# Criminal Offerings Intelligence Registry

A configurable research and investigative information-management framework for recording specific observed offerings involving products, services, and alleged or suspected criminal opportunities, then associating those observations with carefully reviewed generalized offering types.

> Status: Initial framework and browser intake prototype. The static prototype is synthetic-data-only and is not an operational case-management system. It does not determine that a person, account, product, service, or opportunity is criminal.

## Start here
- **[Browser intake prototype](web/index.html)** — five-step demonstration; synthetic data only.
- Project charter: docs/PROJECT_CHARTER.md
- Architecture: docs/ARCHITECTURE.md
- Intake series: docs/intake/INTAKE_SERIES.md
- Field dictionary: docs/intake/FIELD_DICTIONARY.md
- Form module definition: data/intake-form-definition.json
- Generalization: docs/classification/GENERALIZATION.md
- Matching and review: docs/classification/MATCHING_AND_REVIEW.md
- Relationships: docs/classification/RELATIONSHIPS.md
- Evidence and provenance: docs/governance/EVIDENCE_AND_PROVENANCE.md
- Safeguards: docs/governance/SAFEGUARDS.md
- Data schemas: schemas/README.md
- Roadmap: docs/IMPLEMENTATION_ROADMAP.md
- Inventory: INVENTORY.md
- Anomalies: ANOMALIES.md

## Core separation
1. Observation: what was actually encountered, when, where, by whom, and with what provenance.
2. Offering: the particular product, service, opportunity, or bundle represented by one or more observations.
3. Generalized offering type: a reusable analytical class supported by specific observations.
4. Entity and relationship: separately identified actors or objects and typed, sourced connections.
5. Assessment: a reviewable interpretation with its own author, rationale, confidence, and status.

An advertisement, allegation, association, automated match, or suspicious description is not proof of an offense or identity.

## Guiding principles
- Preserve original observations and provenance.
- Separate observed facts, attributed claims, allegations, inferences, and verified findings.
- Support multiple classifications, uncertainty, contradiction, and unknown values.
- Make generalized claims traceable to supporting observations.
- Use jurisdiction-aware legal references and qualified human review.
- Minimize personal data and restrict sensitive records by authorized role and purpose.
- Maintain auditable revisions; do not silently overwrite history.
- Treat automated similarity as a lead for review, never as identity or guilt determination.

## Prototype limitation
The static browser page does not submit, save, or transmit records. It has no authentication, authorization, audit trail, secure backend, or evidence integration. Do not enter real investigative or personal data. Production deployment requires the safeguards and acceptance gates in docs/governance/SAFEGUARDS.md and tests/INTAKE_ACCEPTANCE.md.

This project is an information architecture and workflow design, not legal advice or a determination of criminality.