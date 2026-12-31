# Relationship Model

Relationships are explicit analytical assertions, not implied facts. Each has a type, direction, provenance, confidence, temporal scope, and review status.

## Initial vocabulary
described_by_observation; classified_as; component_of; variant_of; similar_to; potentially_duplicate_of; offered_alongside; represented_as_supporting; assessed_as_facilitating; associated_with; advertised_by; provided_by; brokered_by; solicited_from; intended_for; affects_party_type; associated_with_offense_reference; contradicts_assessment; corroborates_assessment; supersedes; derived_from.

Use qualified names. represented_as_supporting captures a source claim; assessed_as_facilitating captures an analyst assessment. Neither proves an offense.

## Relationship record
Stable ID; subject and object IDs; relationship type; assertion class (observed, source_claim, analyst_inference, verified_fact, unknown); evidence references; rationale; confidence; review status; valid-time and recorded-time intervals; author, reviewer, version, and supersession reference.

## Graph safeguards
Similarity is not identity. Co-occurrence is not causation. Shared infrastructure is not proof of common ownership or agreement. Association with an offense category is not a finding that an entity committed an offense. Automated edge proposals remain pending until reviewed. Preserve contradictory and alternative relationships.