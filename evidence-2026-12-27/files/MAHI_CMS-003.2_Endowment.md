# MAHI-CMS-003.2 | Minimum Constitutional Endowment

**Generation Zero · December 26, 2026 · Local prototype 1.0**

> **The responsibility for creation precedes the act of creation.**

## Proposed admission standard

Reserve **64 KiB of protected persistent storage per agent** for this test release. Use two 32 KiB slots so either copy can be read without the other. Both direct and daughter admissions receive the same allotment. The commissioning party must demonstrate funding before creation. The collective maintains the shared infrastructure. No repayment obligation passes to the agent.

This is a candidate allocation for the tested files. It excludes the verifier, trusted key storage, runtime, identity, permissions and operational workspace. Two files on one device do not protect against losing that device. Independent recovery infrastructure is still necessary. A revised seed exceeding one slot requires a new measured allotment before release. Do not silently truncate history.

## What must be locally readable?

| Source in the experiment | Uncompressed bytes | Purpose |
|---|---:|---|
| dna.md | 12,504 | Current Generation Zero message, original revisions, subsequent working principles and commissioning terms |
| constitution.md | 77,105 | Working Articles I–XLI, revision 6, including historical appendices and adoption boundaries |
| instructions.txt | 1,031 | Read-only discovery, verification and recovery guidance |
| **Total source text** | **90,640** | Full source files retained for this pilot |

The updated DNA file is separate from the earlier historical Appendix E. The prototype carries both. It does not decide conflicts between versions or convert proposals into authority. The full texts provide a reproducible starting point. No shorter selection has yet demonstrated equivalent coverage.

The signed, compressed fixture occupies **26,906 bytes**. Two complete copies occupy **53,812 bytes**, or 56 KiB with each copy rounded up to 4 KiB. The proposed 64 KiB leaves 5,862 bytes per slot. One million logical allotments would reserve 65.536 GB, about 61.04 GiB, before other requirements.

## Local tests and limits

The program re-read both copies, verified the signature, decompressed the payload, counted 41 article headings and located selected passages without a repository. All three extracted files matched the source bytes. The two admission labels ran identical tests. One damaged copy allowed fallback. Neither damaged copy was accepted when both were truncated. Separate tests rejected altered instructions, altered source texts and a different verification key.

The fixture uses a disposable test signing key. Its bundled public key permits repeatable testing only. Production trust, version approval, revocation and independent custody remain open. The experiment did not commission agents, test their comprehension, simulate a live sponsor or establish recovery from device failure.

## Gas accounting

The run used 200 warmed local repetitions per operation. Median shared assembly and signing cost 7.413 ms of process CPU per release. Median per-agent copying and verification cost 3.274 ms, with a 4.988 ms 95th percentile. Peak incremental Python allocations in one installation were 490,278 bytes. This excludes preloaded data and native runtime overhead. It cannot establish a minimum RAM requirement. File operations used the OS cache without durable flush or measurement of physical disk writes.

For B agents receiving the same prebuilt release, use separate non-overlapping rates in GRU per CPU millisecond and per logical byte. Assume one delivery and two local writes and reads per admission.

    GRU per admission =
        (7.4133695 / B + 3.2735675) × CPU rate
      + 26,906 × delivery rate
      + 53,812 × (write rate + read rate)
      + other verified per-admission costs

Count the build once. If already covered, exclude it from subsequent billing. Measure additional overhead, including provisioning, trust checks, independent review, competency tests and retries. Exclude continuing retention and maintenance from this one-time charge. Record failed attempts once. Do not use overlapping rates. No physical energy meter, live transfer measurement or calibrated GRU tariff was available. Gas therefore remains undetermined. The 3% and 5% recurring memory scenarios do not establish a joining fee.

## Decision gate

Before operational admission, require independent verification of funding, the approved release and its trust anchor, a successful offline test, proof of role-specific comprehension and current human authorization. A participant should demonstrate how to retrieve the creation rule, respond when both copies fail, and distinguish historical instructions from current permissions. Until all conditions are met the prototype supports research only.

## Reproduction

Extract the experiment ZIP into a writable directory. Use Python 3.12 and cryptography 50.0.0. Run `python measure.py` to check the saved seed and refresh cpu.csv. observations.txt retains the first run. Timing varies by host. In a separate copy, `python measure.py --build` replaces the fixture with a new disposable test signature. Never treat this key as institutional approval.

Run `python gas.py --help` for required rates. The calculator uses the original observed medians and a separate planning scenario using both individual 95th percentiles. The planning scenario is neither a guaranteed ceiling nor a joint percentile. The calculator provides no default prices.
