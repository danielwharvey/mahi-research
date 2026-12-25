# MAHI • MSE v0.3.5
## Evidentiary independence and chain of custody
**Private pilot • December 24, 2026 • 560 synthetic runs • Eight matched workloads**

**Decision.** Keep Option E as a research candidate. Do not ratify its one-source exception. Test three distinct sources against a two-source minimum under realistic collection times and human review capacity. Neither can solve hidden dependence alone.

At 5% injected common error, three-source C produced fewer false recommendations than dynamic E in every seed (2–9 versus 350–389). But C generated 1,373 referrals on average and left 60 true incidents unresolved. The same incident may incur a delay and a referral. These outcomes cannot establish the number of people or agents actually harmed.

## Same surge, different safeguards

Means per 459-day workload, roughly 21,820 disputed cases per run. The 5% error is forced, not measured. The original control is the prior fresh-panel policy. Custody checks alone reject broken histories but can pass intact false observations.

| Rule | Shared error | False | Missed | True unresolved | Referred | Same day | Lifespan flags | Check gas | Minimum ARP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| original | 5% | 1,080.125 | 17.625 | 4.375 | 32.750 | 99.837% | 0.750 | 0.000 | 57,819.019 |
| custody | 5% | 1,069.750 | 17.625 | 7.125 | 254.250 | 98.822% | 0.750 | 43,639.500 | 26,963.900 |
| A | 5% | 644.250 | 17.625 | 24.250 | 696.875 | 96.797% | 0.750 | 51,838.500 | 23,211.969 |
| B | 5% | 52.750 | 17.625 | 41.250 | 1,305.375 | 92.568% | 225.250 | 55,938.000 | 23,076.533 |
| C | 5% | 3.625 | 17.625 | 60.000 | 1,373.250 | 92.568% | 225.750 | 60,037.500 | 20,547.974 |
| D | 5% | 488.750 | 17.625 | 55.875 | 884.000 | 94.778% | 100.625 | 54,403.500 | 22,438.975 |
| E | 5% | 368.750 | 17.625 | 57.875 | 1,006.000 | 94.228% | 133.875 | 55,734.000 | 22,060.522 |
| E_linked | 5% | 1,046.250 | 17.625 | 57.875 | 328.500 | 95.318% | 133.875 | 55,734.000 | 19,111.342 |
| E2 | 5% | 38.875 | 17.625 | 58.375 | 1,336.375 | 92.568% | 225.625 | 57,536.625 | 22,185.760 |
| E2_linked | 5% | 1,028.625 | 17.625 | 58.375 | 346.625 | 92.568% | 225.625 | 57,536.625 | 17,868.909 |

**How to read the rules.** A, B and C require one, two and three distinct supporting origins. D requires one, two or three for minor, medium or major cases. E starts with D and adds one for uncertainty and one for assumed irreversibility, capped at three. Severity serves as the harm proxy. E2 adds a two-source floor. The linked variants deliberately hide a common error behind different origin labels. E2 was added after the initial results and needs fresh testing.

## Stress response of Option E

| Rule | Shared error | False | Missed | True unresolved | Referred | Same day | Lifespan flags | Check gas | Minimum ARP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| E | 0% | 0.000 | 0.500 | 61.500 | 311.000 | 97.400% | 58.250 | 47,269.125 | 46,241.630 |
| E | 0.1% | 6.750 | 1.250 | 61.250 | 324.625 | 97.340% | 60.625 | 47,434.125 | 45,799.909 |
| E | 0.5% | 35.875 | 2.500 | 60.625 | 383.375 | 97.068% | 67.750 | 48,151.500 | 43,843.433 |
| E | 1% | 74.375 | 3.750 | 60.625 | 454.750 | 96.737% | 76.000 | 49,027.125 | 41,296.275 |
| E | 5% | 368.750 | 17.625 | 57.875 | 1,006.000 | 94.228% | 133.875 | 55,734.000 | 22,060.522 |
| E | 10% | 705.875 | 35.500 | 65.625 | 1,943.375 | 88.274% | 284.250 | 63,372.750 | 6,497.012 |
| E | 25% | 1,348.125 | 50.500 | 154.000 | 8,242.875 | 61.232% | 5,609.750 | 77,267.502 | 1,687.733 |

## What could invalidate the result?

- **Hidden dependence.** At 5%, the mean fell from 368.75 false recommendations under E to 38.875 with the new floor. When all apparently separate observations shared the error, E2 produced 1,028.625. Independent source labels alone are inadequate.
- **Delayed protection.** The evidence gate applies to adverse recommendations. It cannot recover incidents that panels dismissed. Record misses and unresolved incidents separately. Under C at 5%, eventual misses could range from 17.625 to 77.625 per run if unresolved true incidents are all recovered or all missed.
- **Constructive termination.** Lifespan flags measure elapsed time reaching the assumed funded lifespan. They are warnings, not observed terminations. The simulation does not enforce continuity or establish that a delayed recommendation is lawful. No rule is ready for deployment.
- **Costs.** More sources also buy more observations and add assumed delay. This comparison tests policy bundles. It does not isolate the causal effect of the threshold. Average minimum ARP balances can mask temporary funding gaps. Check per-seed records.
- **Custody.** Twenty local functional tests passed, covering intact records, changes, identity and ordering problems, expiry, missing items, duplicate origins and dissent. The replay uses simulated faults rather than signing each case. No detection probability can be extrapolated from the tests.

## Next experiment

Model a finite independent review queue, collect corroboration in parallel, preserve funded time during review and test common-source discovery against known lineage. Hold evidence collection budgets equal across thresholds. Use new workloads and independent replication before selecting a permanent rule.

## Methods and references

See README.md for formulas, assumptions and reproduction. Sixteen matched original control rows reproduced v0.3.4. Each condition has eight workloads. Repeated cases across conditions are paired, not independent new observations. Prior 32-seed averages differ from this subset.

Background reading: [NIST IR 8387, Digital Evidence Preservation](https://www.nist.gov/publications/digital-evidence-preservation-considerations-evidence-handlers) and [cryptography Ed25519 interface](https://cryptography.io/en/latest/hazmat/primitives/asymmetric/ed25519/). The protocol and simulated parameters are MAHI proposals. No standards certification or outside validation is claimed.
