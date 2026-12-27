# MAHI-FGA-A02 Decision 04 — ERC-001 integration
25 December 2026 | Working design approved by Daniel W. Harvey; operational certification withheld.

Supplements Decisions 01–03, retaining all eight Decision 03 safeguards. Extend the Restoration Authority Record; retain TIVP and TCR references. Register ERC-001–007 (A02 finality, A03 independence, A01/A04 authority distinctions, HALT defense sufficiency, A07 cumulative restrictions, A08 legal formation, validation). Independent verification required for closure.

## Adopted principles (verbatim)

The interruption of communication shall neither extinguish a legitimately established constitutional decision nor confer upon any participant an authority that did not exist prior to that interruption. Where the integrity or finality of a decision cannot be independently established, the collective shall preserve the existing evidence and pursue verified reconciliation without permitting unauthorized repetition, substitution or transfer of discretion.

The inability to communicate with an entrusted authority shall never constitute sufficient evidence that its authority has ceased. Constitutional succession shall require independently verifiable evidence of legitimacy, continuity and exclusive authorization.

The inability to obtain sufficient independent verification shall never justify diminishing the verification required to exercise constitutional authority.

## Adopted controls / extended record fields
C01 Unique restoration proceeding identifier
C02 Independently verified authority activation
C03 Frozen electorate and eligibility records
C04 Verifiable randomness commitment
C05 Persistent selection result
C06 Independently verified eligibility decision
C07 Cryptographically linked checkpoint history
C08 Monotonically increasing authority epoch
C09 Defined quorum and finality requirements
C10 Verified transfer of exclusive authority
C11 Independently verified exhaustion state
C12 Irreversible closure except through authorized review

Option D: layered quorum, authority epochs, cryptographic checkpoints and verified expiration. Adaptive risk-based quorum with constitutional minimums and independently verified witness diversity. Initial experimental baseline seven witnesses, five signatures. Membership and threshold established before proceeding; no lowering during interruption.

## Source traceability
Prior authority: MAHI-FGA-A02_Decision_03.md (eight safeguards and Restoration Authority Record); MAHI-FGA_Readiness_Register_v1.2.csv (A02 open); Constitutional_Traceability_Matrix.csv (temporal continuity and witness independence); Verification_Status.md (HSVP preliminary verification). New adoption evidence: Daniel's explicit approvals in current conversation, 25 December 2026. Source snippets retrieved; original bytes not independently hashed in this run. Preserve originals; this is a versioned supplement, not a replacement constitution.

## Experimental record
quorum_test.py and results.json enumerate conflicting certificate pairs under fixed membership and honest non-equivocation. 6090 cases with 0–2 Byzantine witnesses, zero conflicting pairs; 7350 cases with 3 faults, 105 conflicting pairs. This is a combinatorial model, not a live protocol or full A02 suite. Durable locking, cross-epoch fencing, randomness, cessation proof, recovery, exhaustion, time, and actual signatures remain untested. No economic measurement performed.

## Historical certification
WITHHELD. Prior HSVP reports missing original transcripts, complete version histories and independent signatures; 23 clauses without prior exact match and 74 historical quotation review candidates. Immune allocation discrepancy remains open. Independent reviewer and human ratification of completed verification required. No operational closure or legal authorization claimed.
