# CeremonyPreparationProof — Repo34

## Purpose and live state

Offline, standard-library preparation package for the real in-person trust ceremony. Repo34 makes appointment, independence, conflicts, facility/HSM readiness, fingerprint publication channels, evidence-kit completeness, task dependencies, risk and go/no-go prerequisites explicit.

**Live evaluation is fixed to:** preparation INCOMPLETE; ceremony NOT SCHEDULED; production BLOCKED L0. No actual participant has been appointed or verified in this package. Hardware and facility are NOT VERIFIED. No production trust is claimed.

## Commands

    python3 -m cpp initialize
    python3 -m cpp appointments
    python3 -m cpp inventory
    python3 -m cpp channels
    python3 -m cpp evidence-kit
    python3 -m cpp tasks
    python3 -m cpp risks
    python3 -m cpp go-no-go
    python3 -m cpp live-evaluate
    python3 -m cpp verify-audit
    python3 -m cpp build-bundle
    python3 -m cpp verify-bundle
    python3 -m unittest discover -s tests -v
    ./ci.sh

Python standard library only. No installation, network, device, accounts, secrets, real identities, keys, certificates, HSM commands, external connections, deployment or production execution.

## Nine participant seats

1. Root custodian
2. CA operator
3. TSA operator
4. Independent auditor
5. Witness A
6. Witness B
7. Monitor operator A
8. Monitor operator B
9. Owner

The critical four-person separation is root custodian, CA operator, TSA operator and auditor; they must be four different people. The remaining witnesses and monitor operators have independent conflict and control-domain requirements. Every live appointment defaults UNAPPOINTED. Identity, authority, independence, conflicts and evidence references must be reviewed; a self-asserted status or a made-up appointment reference is not evidence.

Conflict declarations are per participant and must be reviewed and mitigated by an independent reviewer before GO. The register stores references, not legal names, identity scans or sensitive personal data.

## Facility and hardware

The inventory includes secure facility, HSM, air-gapped machine, tamper-evident storage, dual-control devices, trusted boot media, independent time source and secure evidence storage. All items default NOT_VERIFIED. Each requires an inspection reference and inspector role. No item is marked ready by initialization.

## Two fingerprint publication channels

Channel A and Channel B must use different administrators, credentials, infrastructure and control domains. The plan specifies publication, independent retrieval, exact SHA-256 comparison and receipt capture. A single channel, shared administration/control plane, missing receipt or failed independent retrieval is NO-GO. No real fingerprint is present in the preparation template.

## Scheduling and go/no-go

GO is derived only when all nine seats are appointed and verified; the four-person separation and conflicts pass; all hardware/facility items are inspected; both channels pass independent retrieval; Repo33 rehearsal evidence is confirmed; the evidence kit and Repo32 mapping are complete; and all task dependencies plus facility/participant confirmations are complete.

Any gap, stale evidence, conflict, absence or unverifiable claim means NO-GO. Scheduling is not inferred from a GO result and is explicitly not performed by this package. Live state remains INCOMPLETE / NOT SCHEDULED / BLOCKED_L0.

## Evidence kit

Repo33 transcript, custody, fingerprint-publication and production-intake schemas are copied into this local package with SHA-256 source hashes. Blank preparation forms cover appointments, conflicts, hardware inspection, channel receipts, scheduling, GO/NO-GO, chain of custody and auditor review. The kit includes Repo32's acceptance fields: synthetic=false, independent review, independently verifiable provenance, custody record, fingerprint cross-check and independent cryptographic verification. Template readiness is not evidence authenticity or production acceptance.

## Task order

P01 scope; P02 critical four; P03 witnesses; P04 monitor operators; P05 facility/hardware; P06 channels; P07 evidence kit; P08 conflicts; P09 rehearsal review; P10 schedule only after all dependencies complete.

## Audit and bundle

Preparation audit is a local SHA-256 hash chain with a strict event allowlist; it excludes names, personal data and secrets. The offline bundle contains blank templates, readiness status, evidence references and the redacted audit. It does not contain private keys, identity documents, actual appointments or production evidence.

## Security limits

- No real keys, certificates, identities, credentials, HSM operations or ceremony execution.
- A status string or reference cannot authenticate a person; independent in-person checks and authoritative records are still required.
- Repo33 schemas are copied read-only; upstream repositories are not modified.
- No network, package install, phone, spend, signup, GitHub, remote Git, publish, deployment or release.
- CI is offline and execution-disabled for production.

## Scheduling gate

P10 is the scheduling task and depends on P05 facility/hardware, P06 two channels, P07 evidence kit, P08 conflict clearance and P09 rehearsal review; those in turn depend on the nine seat appointments. The schedule readiness record separately requires facility/date confirmation and participant attendance confirmation. Repo34 does not make a calendar booking or send invitations. It records only references to independently obtained confirmations. No appointment or schedule is made by initialize.

### Current exact NO-GO

- Nine seats: all UNAPPOINTED; all identity/authority/independence NOT VERIFIED.
- Critical four-person separation: not established.
- Conflict declarations and independent mitigation: missing.
- Secure facility: NOT VERIFIED.
- HSM: NOT VERIFIED.
- Air-gapped machine: NOT VERIFIED.
- Tamper-evident storage: NOT VERIFIED.
- Dual-control devices: NOT VERIFIED.
- Trusted boot media: NOT VERIFIED.
- Independent time source: NOT VERIFIED.
- Secure evidence storage: NOT VERIFIED.
- Fingerprint publication Channel A: NOT VERIFIED.
- Fingerprint publication Channel B: NOT VERIFIED.
- Repo33 rehearsal: source artifact must be present and independently checked.
- Evidence kit: template-ready only; no real evidence.
- P01-P09 tasks: NOT COMPLETE.
- Facility/date confirmation: NOT CONFIRMED.
- Participant attendance: NOT CONFIRMED.

The computed go-no-go.json contains the machine-readable missing-item list. The exact live verdict is NO_GO; preparation INCOMPLETE; ceremony NOT SCHEDULED; production BLOCKED_L0.

## Participant independence checks

The appointment validator rejects duplicate participant references, self-verification, missing appointment/authority/verification receipt references, unresolved declared conflicts and non-PASS seat criteria. It also checks that monitor operators do not share infrastructure or control-domain references and that the two witnesses do not share organizational or control-domain references. Reference fields are pointers to independently inspected records, not claims of identity verification by Repo34.
