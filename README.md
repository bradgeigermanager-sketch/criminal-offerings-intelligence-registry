# Criminal Offerings Intelligence Registry

A configurable information-management framework for recording specific observed offerings involving products, services, information, access, and opportunities, then associating those observations with carefully reviewed generalized offering types.

> Status: Framework and synthetic-data-only browser prototype. This is not an operational case-management system and does not determine that a person, account, product, service, or opportunity is criminal.

## Start here
- [Browser intake prototype](web/index.html) — synthetic data only.\n- [Registry explorer](web/explorer.html) — synthetic categories, offerings, relationship assertions, and taxonomy history.
- [Project charter](docs/PROJECT_CHARTER.md) · [Architecture](docs/ARCHITECTURE.md) · [API/service boundary](docs/architecture/API_CONTRACT.md)
- [Composite offering decomposition](docs/architecture/COMPOSITE_OFFERINGS.md) · [Record lifecycle](docs/architecture/RECORD_LIFECYCLE.md) · [Registry explorer design](docs/architecture/REGISTRY_EXPLORER.md)
- [Twelve-module intake](docs/intake/INTAKE_SERIES.md) · [Form definition](data/intake-form-definition.json) · [Field dictionary](docs/intake/FIELD_DICTIONARY.md)
- [Generalization](docs/classification/GENERALIZATION.md) · [Matching and review](docs/classification/MATCHING_AND_REVIEW.md) · [Taxonomy governance](docs/classification/TAXONOMY_GOVERNANCE.md)
- [Relationship model](docs/classification/RELATIONSHIPS.md) · [Relationship schema](schemas/relationship-assertion.schema.json)
- [Evidence and provenance](docs/governance/EVIDENCE_AND_PROVENANCE.md) · [Safeguards](docs/governance/SAFEGUARDS.md) · [Review workflows](docs/governance/REVIEW_WORKFLOWS.md) · [Data quality](docs/governance/DATA_QUALITY_AND_ANOMALIES.md)
- [Taxonomy seed](data/taxonomies/offering-type-seed.json) · [Taxonomy changelog](data/taxonomies/CHANGELOG.md)
- [Schemas](schemas/README.md) · [Quality rules](tests/QUALITY_RULES.md) · [Intake acceptance](tests/INTAKE_ACCEPTANCE.md) · [Explorer acceptance](tests/EXPLORER_ACCEPTANCE.md)
- [Roadmap](docs/IMPLEMENTATION_ROADMAP.md) · [Inventory](INVENTORY.md) · [Anomalies](ANOMALIES.md)

## Core record distinctions
1. **Observation:** what a source or observer encountered, with time and provenance.
2. **Specific offering:** a particular represented product, service, information item, access claim, opportunity, or composite.
3. **Generalized offering type:** a reusable analytical category with explicit boundaries and version history.
4. **Relationship assertion:** a typed connection attributed to a source claim, analyst assessment, corroborated fact, or unresolved proposition.
5. **Assessment and review:** an attributable interpretation with evidence, rationale, confidence, status, and revision history.

A listing, allegation, association, automated match, or suspicious description is not proof of an offense or identity.

## Composite offerings
One observation can connect to multiple distinct offering records. Components can be independently classified and connected by evidence-linked relationships. Co-occurrence, similarity, graph proximity, or a source's representation does not by itself establish identity, coordination, intent, causation, or culpability.

## Guiding principles
- Preserve source observations and provenance.
- Separate facts, attributed claims, allegations, inferences, and verified findings.
- Preserve unknown, not collected, withheld, not applicable, pending verification, and disputed states.
- Make classifications and relationship assertions traceable to evidence.
- Use jurisdiction-aware legal references and qualified human review.
- Minimize personal data; enforce authorized purpose and role.
- Maintain append-only revisions and auditable decisions.
- Treat automated similarity as a retrieval aid only, never as a person-level guilt or risk determination.

## Prototype and security limitations
The static browser page does not submit or persist records. It has no authentication, authorization, audit trail, secure backend, or evidence integration. Do not enter real investigative or personal data. The repository and any public demo must contain synthetic material only. Production use requires legal, privacy, security, access-control, evidence-handling, and operational acceptance reviews.

This project is information architecture and workflow design, not legal advice or a determination of criminality.