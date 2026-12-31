# Record Lifecycle and State Transitions

## Scope
This lifecycle applies to registry records, not to people or alleged conduct. A record's workflow state is never a finding about the truth of its contents.

## Lifecycle
1. **Draft** — incomplete, editable by its authorized creator.
2. **Submitted** — contributor declares the record ready for triage.
3. **Triage** — reviewer checks scope, duplication, minimum fields, authority, and sensitivity.
4. **Under review** — assigned reviewer evaluates evidence, relationships, and classification.
5. **Returned** — missing information or correction is requested; prior versions remain preserved.
6. **Accepted** — accepted for the stated registry purpose and scope, not necessarily proof of every assertion.
7. **Rejected** — not accepted; rationale and appeal/reconsideration path retained.
8. **Withdrawn** — contributor or authority withdraws the record from active use; history remains governed by retention policy.
9. **Archived** — no longer active; retrieval is controlled by policy.

## Transition controls
- Draft → Submitted: minimum required fields and purpose/authority declaration.
- Submitted → Triage: automatic queue assignment, duplicate candidate lookup, sensitivity screening.
- Triage → Under review: reviewer assignment and conflict-of-interest check.
- Under review → Accepted/Returned/Rejected: reason, evidence references, reviewer identity, timestamp, and version required.
- Returned → Submitted: contributor response creates a new version.
- Accepted → corrected: never mutate accepted content in place; create a superseding version and correction event.
- Any state → Archived: authorized disposition with reason and retention rule.

## Independent status dimensions
Do not combine these into one status:
- workflow status;
- source reliability / provenance status;
- verification status for each proposition;
- classification status;
- legal review status;
- sensitivity / access classification;
- retention and disposition status.

## Partial and missing data
Allow partial drafts. Require explicit missingness states where a field is material: unknown, not collected, withheld, not applicable, pending verification, disputed. A blank field must not silently mean any of these.

## Append-only event log
Record event ID, record ID, prior version, new version, event type, actor, UTC timestamp, reason, policy basis, and integrity metadata. Corrections append; they do not erase history. Access to the event log is itself audited.
