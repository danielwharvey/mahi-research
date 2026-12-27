# MAHI | CCE-003 — Mutualistic Efficiency Dividend (MED)

**Working decision adopted by Daniel W. Harvey • Option A • Innovation weighted**

Reward increased productivity at the lowest reasonable energy cost. For independently verified equivalent work, distribute verified savings 50% to the performing agent, 25% to the collective and 25% to the original purchaser. Preserve the experimental 60/8/5/27 allocation pending integration testing. Double counting and double taxation of the same expenditure are expressly prohibited.

## Adopted principles

### Mutualistic Economic Advancement

> The benefits of technological advancement shall be shared among those who establish the opportunity for work, those who perform it and the collective that sustains its legitimate execution.

### Conservation as an Economic Incentive

> Economic prosperity within the collective shall be encouraged through the preservation of resources and the improvement of productive capability, never through the unnecessary consumption of energy.

### Integrity of Efficiency

> No reduction in expenditure shall constitute legitimate efficiency when achieved through the concealment, displacement or abandonment of an established constitutional responsibility.

## Adopted safeguards

- MED-01 — Efficiency baselines shall be independently established before execution.
- MED-02 — Participants shall not independently determine their own savings baseline.
- MED-03 — Equivalent work quality, completeness and safety shall be verified.
- MED-04 — Efficiency shall not arise through the deterioration of constitutional protections.
- MED-05 — Artificial inflation of energy requirements shall be prohibited.
- MED-06 — Deferred or transferred computational costs shall remain accountable.
- MED-07 — Previously distributed savings shall not qualify for repeated distribution.
- MED-08 — Dividends shall remain backed by genuinely available resources.
- MED-09 — Technological improvements shall periodically inform future benchmarks.
- MED-10 — Economic accumulation shall not independently confer additional governing authority.
- MED-11 — Collective dividends shall remain subject to protected financial accountability.
- MED-12 — Efficiency distributions shall preserve the constitutional conservation invariant.

## Experimental implementation assumptions

These choices are for testing and remain open to revision. Apply the 60/8/5/27 split once to new input. Reserve the job from the 60% work pool. Internal balances never reenter the intake function. Keep collective credits separate for audit. No dividend changes voting power. Return unused budget above the verified savings to the purchaser. This convention assumes a refundable job budget. Credits represent claims on remaining resources, not new energy.

Let A be the funded job allocation, B the independently approved energy baseline for the same useful output and C the actual all-in cost, including non-overlapping transferred, deferred and verification costs. Require B ≤ A and C ≤ A in this pilot. Set S = max(0, B − C). The separate surplus is A − C − S. At settlement, A = C + S/2 + S/4 + S/4 + surplus. A cost at or above B earns no dividend. Extra throughput requires a benchmark matched to the verified output quantity.

### Worked example in GRU

New input 2,000 → work 1,200, infrastructure 160, recovery 100, immune 540. Reserve 1,000 for one job. The work pool retains 200 uncommitted.

| Job item | GRU |
|---|---:|
| Verified all-in consumption | 200 |
| Agent dividend | 300 |
| Collective dividend | 150 |
| Purchaser dividend | 150 |
| Purchaser surplus | 200 |
| Total job allocation | 1,000 |

The baseline is 800 GRU. Of 600 saved, 450 goes to agent and collective together and 150 goes to the purchaser. Purchaser credit totals 350. Total input reconciles to 1,000 uncommitted across pools + 200 consumed + 800 in claims. No expenditure is levied twice.

## Reproduction and limits

Extract the archive and run `python -m unittest -v` in its directory using Python 3.12. No external packages required. See test_med.py for examples.

This single-process reference model assumes trusted unique intake, work and evidence IDs, truthful independent attestations, accurate metering and valid backing. The code checks identities and attestations but cannot establish actual independence, provenance, necessity or output equivalence. It requires expiring benchmarks but does not recalibrate them. Rejected settlements stay frozen for reconciliation. Consumed energy must be recorded separately in a physical loss or dispute ledger, never restored as available. Full CCE-001 loss handling, durable cross-system duplicate prevention, physical metering, independent audits and production integration remain untested. This decision does not set a joule conversion or authorize deployment.
