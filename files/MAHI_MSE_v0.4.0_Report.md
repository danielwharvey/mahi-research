# MAHI | Immune reliability and review capacity
**MSE v0.4.0 • Private research candidate • December 24, 2026**

## Decision

Keep 2/3/5 observations, 4/6/10 candidate channels and the 27% protection envelope. Test two independent checks of declared dependencies and a fresh review before continuing a protective hold. Set human intake capacity to 32 with on-demand capacity through 128 in the simulation. For cost testing, select 20.50% Sentinel and 6.50% ARP of total base gas. Leave the constitutional funding split unchanged pending measurement. No single configuration guarantees reliability.

## What the review found

Three separately tasked internal AI reviewers examined evidence, oversight financing and queues. They identified dependence between verifiers, the bypass of disputed-case review when Sentinel and ARP agreed, inconsistent pricing, and delays that began before human intake. The reviewer examining first-line resources favored keeping the current funding split. The larger ARP share below is the result of pricing additional workload. It is not a consensus recommendation or outside peer review.

The design draws on the [NIST AI RMF Measure function](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/) for benchmarking and independent review and [NASA Langley’s summary of Knight and Leveson](https://shemesh.larc.nasa.gov/fm/fm-why-def-reject.html) for the risk of correlated failures. Neither source supplies MAHI’s probabilities or endorses this design.

## Security and rights

Original eight workloads, means per 459 days with 5% forced panel error and all planted spanning dependencies disguised. These numbers are consequences of assumptions. They do not measure deployed performance.

| Policy | False panel recommendations | Wrongful initial holds left unchallenged | Genuine holds challenged |
|---|---:|---:|---:|
| Prior model | 25.250 | 1,146.000 | 0 |
| One check with false alarms | 25.125 | 1,146.000 | 0 |
| Two checks, independent draws | 4.750 | 52.875 | 313.875 |
| Second check copies half the time | 15.125 | 608.750 | 155 |
| Second check always copies | 25.125 | 1,146.000 | 0 |

The hold model assumes a fresh check can identify 95% of erroneous holds. The apparent improvement there is largely built into the scenario. All policies still produced the same initial wrongful holds. The new safeguard contests continuation only. In the independent arm 1,407 extra reviews were needed on average. An average of 565.5 genuine incidents went unflagged. True disputed incidents left unresolved rose from 76.375 to 79.5. The additional eight workloads produced 21.625 versus 4 false panel recommendations and 1,141 versus 55.375 wrongful holds left unchallenged. Both groups use the same generator.

## Reliability under surge

With independent checks, the new hold cases overwhelm a 48-slot ceiling during the 25% shared-error stress test. At 48, intake added 3,923.375 deadline breaches on average in the original hidden-dependency workloads. A flexible 64-slot ceiling was the smallest flexible ceiling tested with zero added breaches across the independent-check runs. Its maximum daily backlog reached 1,118. A 96-slot ceiling reduced that maximum to 49 and 128 to 10. The proposed 128 is an on-demand ceiling assuming instant availability, not a permanent staffing requirement.

Even with 128, 668.125 cases on average had already reached their deadline before intake in the original severe scenario. Faster intake cannot restore lost time. Human decisions, funded continuity during review and timely evidence collection still need testing.

## Reserve sensitivity

The funding replay projects the cost of the full work even when cash would run out. Eleven splits were compared using the worst remaining fraction of each fund across 48 normal-revenue workloads per cost level. Under 5 gas per first review, 22% Sentinel and 5% ARP gave the strongest minimum margin. At 20 gas and when protecting against both prices, 20.5% and 6.5% led the grid with at least 22.48% remaining in each fund at daily close. The same split ranked first on both seed groups when both prices were considered.

Under the new independent-check workload, the existing 23.83/3.17 split showed a shortfall in 80 of 96 normal-revenue projections. The candidate showed none. Under a 40% revenue loss for 230 days every split failed somewhere. Moving money to ARP exposes Sentinel to higher shortfalls. The candidate’s largest separate deficits were 1,640,644.69 gas for Sentinel and 422,494.81 for ARP. A hypothetical separate 1.70 million plus 0.45 million backstop covers the modeled deficits by construction, increasing required available capital from 9 million to 11.15 million. There is no evidence those extra resources exist. No additional tax is proposed.

## Before adoption

Measure verifier agreement on labeled errors with genuinely separate data sources, the cost of first review, available human throughput, and time to completed decisions. Test continuity before referral and performance under actual funding constraints. Retain human authorization and separate oversight. The candidate cannot be treated as the most secure possible configuration. Reproduction with the same code checks arithmetic, not external validity.
