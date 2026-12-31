# Matching, Classification Suggestions, and Human Review

## Purpose
Help analysts discover potentially relevant generalized offering types without turning similarity into a finding. This specification describes candidate retrieval and review, not automated criminality detection.

## Candidate retrieval stages
1. Normalize only for search: case folding, whitespace normalization, conservative tokenization. Preserve the original text unchanged.
2. Retrieve candidates by broad offering kind and approved taxonomy terms.
3. Compare explicitly declared descriptive dimensions: claimed purpose, assessed function, offering components, represented audience, and context.
4. Present candidates with matched dimensions, missing dimensions, conflicting dimensions, taxonomy version, and supporting records.
5. Allow the reviewer to accept, reject, defer, or propose a new category with a written rationale.

## Hard constraints
- Never score or rank a person as criminal.
- Never infer identity, ownership, coordination, intent, or causation from textual similarity or graph proximity.
- Never treat a source's claim as an established function.
- Do not collapse products, services, information, access, and opportunities into one record merely because they appear in one solicitation.
- Do not silently discard conflicting evidence or legitimate/dual-use explanations.
- Similarity is a retrieval aid only; no numeric score is a probability of criminality or truth.

## Classification proposal record
A proposal contains a candidate generalized type, definition, inclusion and exclusion criteria, known variants, counterexamples, supporting offering IDs, contradictory observation IDs, taxonomy version, author, rationale, confidence, and review state.

## Review outcomes
- accept_existing: map the offering to an existing type and record why.
- propose_new: create a candidate type, not accepted until steward review.
- split_candidate: propose narrower categories when a category combines materially different phenomena.
- merge_candidate: propose consolidation when boundaries are indistinguishable and evidence supports it.
- defer: preserve the unresolved state and missing evidence.
- reject: record why the proposed mapping is not supported.

## Boundary and grain-size review
A category should be neither so broad that it loses meaningful distinctions nor so narrow that every individual listing becomes its own category. Reviewers should document:
- necessary defining characteristics;
- optional/contextual characteristics;
- near-neighbor categories and their distinguishing features;
- inclusion and exclusion examples;
- counterexamples and dual-use cases;
- the evidence threshold for acceptance;
- what would cause a split, merge, or deprecation.

## Evaluation
Benchmark candidate retrieval separately from analyst decisions. Track top-k relevance, false candidate rate, missed-category rate, inter-reviewer agreement, category churn, split/merge reversals, and review time. Publish denominators, sampling method, and limitations. Never optimize solely for agreement if reviewers share a systematic error.