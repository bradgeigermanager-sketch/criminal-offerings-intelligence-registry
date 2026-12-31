# Anomaly and Open-Question Register

| ID | Item | Status | Required action |
|---|---|---|---|
| AN-001 | Jurisdiction-specific offense taxonomy not selected | Open | Add mapping only after legal review |
| AN-002 | Evidence-system integration contract undefined | Open | Identify approved repository and reference protocol |
| AN-003 | Production authority and retention policy undefined | Open | Complete legal, privacy, and records review |
| AN-004 | Authentication and role model not implemented | Open | Specify identity provider, roles, and audit |
| AN-005 | Cross-record semantic validation not implemented | Open | Add reference and workflow validation |
| AN-006 | Automated recursive inventory generation not implemented | Open | Add manifest generation and drift checks |
| AN-007 | Production web intake runtime not implemented | Open | Current page is a static synthetic-data-only prototype |
| AN-008 | Full application-level tests not executed | Open | Add browser tests, schema-instance validation, and integration tests |
| AN-009 | Form prototype does not yet render all twelve modules from form definition | Open | Drive conditional sections from data/intake-form-definition.json |
| AN-010 | Classification candidate retrieval is currently prompt-only | Open | Implement explainable retrieval service with human review |
| AN-011 | Pages deployment and hosting decision not made | Open | Decide whether to publish only the synthetic prototype after review |
| AN-012 | Public repository is not suitable for real investigative records | Persistent safeguard | Keep real records in an authorized, secured system; never commit them here |

## Inventory and consistency checks
Flag missing manifest entries, missing files, untracked files, unexplained additions, renames, duplicate identifiers, broken references, schema/field-dictionary drift, and stale inventory timestamps. Review findings before changing or deleting project content.

## Interpretation
An undefined field, taxonomy, relationship, source, or workflow is an anomaly to investigate, not permission to guess a value. Preserve unknown, not collected, withheld, not applicable, pending verification, and disputed as distinct states.