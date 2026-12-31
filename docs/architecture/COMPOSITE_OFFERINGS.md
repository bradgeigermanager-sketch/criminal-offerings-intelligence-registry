# Composite Offerings and Component Decomposition

## Problem
A single advertisement, solicitation, or report can represent several distinct things: a product, a service, information, access, an opportunity, an intermediary role, or a bundle. Treating the entire representation as one undifferentiated offering hides important distinctions and creates false associations.

## Model
Represent each independently meaningful component as its own offering record. Connect the records through explicit, typed relationship assertions. Keep the source observation as the common provenance anchor.

Example using wholly fictional, abstract placeholders:
- Observation O-1: one source presents a package.
- Offering A: a broadly described product.
- Offering B: an information-related service.
- Offering C: an opportunity claim.
- Relationship R-1: source represents B as supporting C.
- Relationship R-2: source presents A as part of the same package as C.

The example does not imply that the source's representation is accurate, that the components were delivered, or that participants coordinated.

## Decomposition criteria
Create a separate offering when a component has one or more of:
- a distinct claimed deliverable or function;
- a different offering kind;
- a separately represented provider or intermediary;
- a distinct lifecycle or transaction status;
- an independently classifiable generalized type;
- separate evidence or counterevidence;
- materially different legal, safety, or dual-use considerations.

Do not split merely because a description contains multiple nouns. Do not merge distinct components merely because they appear in the same listing.

## Relationship assertion requirements
Every relationship assertion records:
- subject and object IDs;
- predicate from a controlled vocabulary;
- assertion class: source_claim, analyst_assessment, corroborated_fact, or unresolved;
- evidence references;
- direction and temporal scope where relevant;
- rationale and confidence;
- author, reviewer, and version.

## Graph safeguards
- Co-occurrence is not identity.
- Similarity is not equivalence.
- A claimed support relationship is not proof of actual facilitation.
- A relationship edge does not establish knowledge, intent, agreement, or culpability.
- Graph distance is not evidentiary strength.
- Missing edges do not establish absence of a relationship.
- Contradictory and superseded assertions remain inspectable subject to access policy.
