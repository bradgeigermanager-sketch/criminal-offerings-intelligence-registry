# Data Quality and Anomaly Review

## Principle
Anomaly means a condition that merits examination, not an instruction to guess, repair, or infer. Preserve the original value and provenance while recording a proposed correction separately.

## Quality dimensions
- Completeness: required fields present or explicitly marked missing.
- Validity: values conform to schema and controlled vocabulary.
- Consistency: references, dates, versions, and status dimensions agree.
- Uniqueness: duplicate candidates are surfaced without auto-merging.
- Referential integrity: linked records exist and are accessible to the reviewer.
- Provenance: claims trace to source references and collection events.
- Temporal integrity: event ordering and effective intervals are coherent.
- Classification quality: category boundaries and mappings are reviewable.
- Privacy: collection and access are proportionate to declared purpose.
- Auditability: every material change has an attributable event.

## Anomaly classes
- missing_required_field;
- unknown_value_without_missingness_reason;
- invalid_controlled_value;
- broken_reference;
- duplicate_candidate;
- conflicting_assertions;
- impossible_or_ambiguous_date;
- stale_taxonomy_version;
- category_boundary_overlap;
- unsupported_relationship;
- provenance_gap;
- excessive_or_unnecessary_personal_data;
- scope_or_authority_mismatch;
- inventory_manifest_drift;
- unexpected_publication_of_restricted_content.

## Severity
- informational: quality improvement suggested, no immediate workflow block.
- warning: reviewer attention required before acceptance.
- blocking: unsafe, unauthorized, invalid, or structurally inconsistent; acceptance prohibited pending resolution.
- critical: possible disclosure, access-control failure, integrity compromise, or prohibited data exposure; initiate incident procedure.

## Resolution record
Each anomaly stores ID, affected record/version, detection method, severity, description, evidence, owner, status, proposed action, resolution rationale, reviewer, and timestamps. Do not auto-correct substantive facts. A duplicate candidate is a lead for comparison, not permission to merge.
