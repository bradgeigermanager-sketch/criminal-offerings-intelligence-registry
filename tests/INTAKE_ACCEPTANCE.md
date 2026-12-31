# Intake Prototype Acceptance Tests

The current browser prototype is a synthetic-data-only front-end demonstration. These are acceptance criteria for the prototype and future production implementation.

## Prototype checks
- [ ] User can move through all five steps and return to prior steps.
- [ ] At least one offering kind is required; Unknown is an explicit option.
- [ ] Multiple offering kinds can be selected.
- [ ] Source status and verification status are separate.
- [ ] Specific offering and generalized type proposal are separate objects with distinct IDs.
- [ ] Source reference is represented as a controlled reference, not a sensitive source URL.
- [ ] Candidate prompts are descriptive and never claim a criminality finding.
- [ ] Preview labels record as draft and not reviewed.
- [ ] No network submission, browser storage, analytics, or third-party script is used.
- [ ] The page clearly warns against entering real investigative data.

## Production gates
- [ ] Authentication and role-based access control.
- [ ] Purpose/authority declaration and jurisdiction-specific policy checks.
- [ ] Server-side validation and immutable version/audit events.
- [ ] Approved evidence-store integration with provenance and custody.
- [ ] Encryption, retention, legal hold, disclosure, correction, and redaction workflows.
- [ ] Threat model and privacy impact assessment.
- [ ] Human review for identity resolution, legal association, and classification.
- [ ] Accessibility testing and usability testing with authorized users.
- [ ] No public hosting of real records or operational data.
