# SHIRMANI Supreme Independent Verification Ledger

## Purpose

Create an explicit boundary between automated preparation/QC and independent verification.

The ledger does not manufacture verification. It counts only records that contain the required evidence declarations and, for VERIFIED records, a human or external-auditor attestation reference.

## Verification rule

A record must contain:

- source record identity;
- clearly defined claim and verification scope;
- one or more non-empty evidence references;
- a documented verification method;
- a valid ISO-8601 review timestamp with timezone;
- stated limitations.

A VERIFIED record additionally requires:

- reviewer type HUMAN or EXTERNAL_AUDITOR;
- reviewer attestation reference;
- SHA-256 digest of the attestation artifact.

AI-assisted review may be recorded as REVIEW, but an AI identity cannot independently attest VERIFIED.

## Important limitation

The ledger validates record structure, declared reviewer type, attestation reference and digest format. It does **not** authenticate the reviewer, verify the attestation signature, or independently establish that the underlying claim is true. Those require a separately trusted review process. A digest is an integrity identifier, not proof of reviewer identity.

## Fail-closed states

REGISTERED → UNVERIFIED → REVIEW → VERIFIED

BLOCKED remains terminal until its blocking condition is resolved.

If no eligible verification records exist, the ledger reports:

- verified_count = 0;
- verification_completion_percent = 0;
- status = AWAITING_INDEPENDENT_EVIDENCE.

No target count is converted into a claim of completion.

## Five-minute audit

The ledger audit scans the verification-record directory, validates every record against the schema, counts states, and reports blockers and completion percentage.

## Independence boundary

Automation validates structure and declared attestations. It does not itself become the independent verifier. Human review or another genuinely independent verification process remains responsible for the substantive verification decision.
