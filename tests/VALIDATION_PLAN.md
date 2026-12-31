# Validation Plan

## Structural
- Validate JSON schemas against Draft 2020-12.
- Validate examples against schemas.
- Check identifiers, enumerations, timestamps, and versions.
- Check cross-record references and permitted target types.

## Semantic
- An observation is not silently treated as an offering.
- An offering is not silently treated as a generalized type.
- Every classification has a taxonomy version and rationale.
- Every relationship has assertion class and review status.
- Missingness states remain distinct.
- Source claims are not relabeled as verified facts without review.

## Governance
Test least privilege, access/export audit events, append-oriented corrections, exclusion of restricted data from public exports, retention, redaction, and safeguards against automated enforcement decisions.

## Benchmarks
Track inter-reviewer agreement, duplicate-suggestion precision, false-match rate, category stability, unresolved classification rate, evidence completeness, correction frequency, and review time. Report denominators and limitations.