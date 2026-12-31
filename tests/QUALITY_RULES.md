# Registry Quality Rules

## Structural rules
- Every record ID is unique within its record type.
- Every referenced record exists or is explicitly marked unresolved.
- No relationship may point to itself.
- A relationship subject and object must be valid record identifiers.
- A record's version increases monotonically.
- Accepted records cannot be overwritten in place.
- Taxonomy mappings must reference an existing taxonomy version.
- Superseded records must identify their successor where known.

## Semantic rules
- An observation is not an offering; an offering is not a generalized type.
- A source claim is not an analyst assessment.
- An analyst assessment is not a corroborated fact.
- Similarity is not identity or duplication.
- Association is not causation, coordination, intent, or culpability.
- A legal label requires jurisdiction, effective date, and legal review.
- A missing field must not be interpreted as a negative finding.
- A dual-use item must retain legitimate-use context and uncertainty.
- Automated candidate retrieval cannot determine criminality or person-level risk.

## Test strategy
1. Schema validation against Draft 2020-12.
2. Positive and negative schema-instance fixtures.
3. Referential-integrity tests.
4. State-transition tests.
5. Taxonomy version migration tests.
6. Duplicate-candidate and contradiction-preservation tests.
7. Privacy and access-control tests.
8. Browser accessibility and keyboard-navigation tests.
9. Audit-event immutability tests.
10. Public-build secret and sensitive-data scanning.

Use synthetic fixtures only. Do not include real people, accounts, investigative records, or operationally enabling details in test data.
