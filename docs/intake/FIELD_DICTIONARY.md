# Field Dictionary

## Common envelope
- id: stable UUID.
- record_status: draft, submitted, under_review, accepted, returned, rejected, withdrawn, archived.
- created_at / updated_at: UTC timestamps.
- created_by: authenticated contributor identifier.
- version: additive record version.
- jurisdiction: structured reference; may be unknown.
- source_status: direct_observation, attributed_claim, third_party_report, derived_summary, unknown.
- verification_status: unverified, partially_correlated, corroborated, verified_for_defined_fact, disputed, unknown.
- confidence: very_low, low, moderate, high, not_assessed.
- review_status: not_reviewed, pending, accepted, returned, rejected.

## Missingness semantics
- unknown: value is not known.
- not_collected: value was not sought or collected.
- withheld: value exists but is restricted.
- not_applicable: field does not apply.
- pending_verification: value or claim awaits verification.
- disputed: credible sources conflict.

Do not overload empty strings or null to represent all missingness states.

## Initial identification
Observed title; source-faithful description; neutral normalized description; one or more offering kinds; observation time; collection time; source reference; jurisdiction or broad geographic scope; initial concern stated descriptively rather than as a legal conclusion.

## Offering
Normalized working name; offering kind; claimed purpose; assessed function; intended audience; availability claim; lifecycle status; dual-use status; related offering identifiers.

## Opportunity
Non-procedural summary of proposed activity; represented benefit; broad affected-party categories; participation context; outcome status. Distinguish source claims from assessed facts.

## Commercial characteristics
Where relevant and lawfully collected, record advertised price, currency, broad payment model, recurring/one-time claim, and transaction status. Never store credentials, payment secrets, private keys, or instructions for illicit transactions.

## Entity and role
Distinguish observed account, alias, organization, and verified natural-person identity. Roles are scoped to an offering or observation: advertiser, seller, provider, broker, recruiter, intermediary, customer, participant, beneficiary, affected party, alleged actor, verified actor, unknown.

## Assessment
Every assessment includes proposition, author, time, evidence references, rationale, confidence, status, reviewer, and revision history.

## Browser prototype notes
The prototype accepts only a synthetic-data demonstration. Source reference identifiers should be opaque controlled references (UUIDs or other approved reference keys), never raw evidence content or credentials. A production service must validate references against its authorized evidence integration.