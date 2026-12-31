# Criminal Offerings Intelligence Registry

A configurable research and investigative information-management framework for recording specific observed offerings involving products, services, and alleged or suspected criminal opportunities, then associating those observations with carefully reviewed generalized offering types.

> Status: Initial framework draft. This repository defines data structures, intake workflows, classification governance, and a future web application. It is not an operational case-management system and does not determine that a person, account, product, service, or opportunity is criminal.

## Start here
- Project charter: docs/PROJECT_CHARTER.md
- Architecture: docs/ARCHITECTURE.md
- Intake series: docs/intake/INTAKE_SERIES.md
- Field dictionary: docs/intake/FIELD_DICTIONARY.md
- Generalization: docs/classification/GENERALIZATION.md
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

This project is an information architecture and workflow design, not legal advice or a determination of criminality.