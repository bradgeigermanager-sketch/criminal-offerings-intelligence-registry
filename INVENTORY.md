# Repository Inventory

Human-readable inventory maintained alongside inventory/manifest.json. The manifest is the path-level registry; this document groups files by function.

| Area | Files / purpose |
|---|---|
| Project | README.md; docs/PROJECT_CHARTER.md; docs/ARCHITECTURE.md |
| Browser prototypes | web/index.html — synthetic intake; web/explorer.html — synthetic category, offering, relationship, and history explorer |
| Intake | docs/intake/INTAKE_SERIES.md; docs/intake/FIELD_DICTIONARY.md; data/intake-form-definition.json |
| Record architecture | docs/architecture/RECORD_LIFECYCLE.md; docs/architecture/COMPOSITE_OFFERINGS.md; docs/architecture/API_CONTRACT.md; docs/architecture/REGISTRY_EXPLORER.md |
| Classification | docs/classification/GENERALIZATION.md; MATCHING_AND_REVIEW.md; TAXONOMY_GOVERNANCE.md; RELATIONSHIPS.md |
| Governance | docs/governance/EVIDENCE_AND_PROVENANCE.md; SAFEGUARDS.md; REVIEW_WORKFLOWS.md; DATA_QUALITY_AND_ANOMALIES.md |
| Schemas | schemas/*.schema.json and schemas/README.md |
| Taxonomy | data/taxonomies/offering-kinds.json; offering-type-seed.json; CHANGELOG.md |
| Examples | examples/illustrative-records.md |
| Tests and validation | tests/VALIDATION_PLAN.md; INTAKE_ACCEPTANCE.md; EXPLORER_ACCEPTANCE.md; QUALITY_RULES.md; scripts/validate_registry.py |
| Automation | .github/workflows/schema-validation.yml |
| Registry maintenance | inventory/manifest.json; ANOMALIES.md |

The manifest enumerates the tracked files known to this branch. Run `python scripts/validate_registry.py` to validate JSON Schema syntax, JSON documents, and listed manifest paths. This does not yet prove application behavior or inventory completeness against every Git-tracked file.

The explorer uses embedded synthetic examples and is not connected to schemas or a backend. Do not infer production readiness from the presence of a browser interface.

Do not infer completeness from partial directory listings. Review additions, removals, renames, unexplained files, and scope anomalies before changing or deleting project content.
