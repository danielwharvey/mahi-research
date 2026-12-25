# MAHI | Restitution exposure review
**December 25, 2026 · Article XXXVIII · Adopted evaluation rate of 8%**

## Decision

Use 8% of each eligible allocation as the initial evaluation rate. Keep the permanent rate open. The records reviewed contain synthetic experiments and no verified operational case series. The Working Constitution still lists operational activation as pending. An unknown incidence rate cannot be entered as zero. The dedicated liquidity simulation below uses hypothetical awards. Administrative stress testing remains deferred.

## Existing simulated evidence

MSE v0.3.0, Experiment 01 used the same 32 synthetic worlds per policy with 10,000 initial Agents and 459 simulation cycles. The measures below derive from rounded means. Cycles in this experiment are not automatically Article XXXIX Work Intervals.

| Policy | Wrongful holds | Holds per 100 replay cycles | Wrongful Agent-days | Days per hold | Modeled gas set aside | Missed incidents |
|---|---:|---:|---:|---:|---:|---:|
| Sentinel decision alone | 4675 | 1018.52 | 12696 | 2.72 | 25392 | 558 |
| ARP confirmation required | 232 | 50.54 | 631 | 2.72 | 1262 | 880 |
| Second opinion on disagreements | 320 | 69.72 | 871 | 2.72 | 1742 | 575 |

Frequency here is a count per unit of simulated time. It does not estimate a participant’s probability of experiencing a wrongful hold. Severity uses total modeled wrongful Agent-days divided by holds. It reflects planned timers, not verified time to restoration. Gas is two units per planned day in the model. It excludes restitution awards, actual disbursements, adverse decisions without holds, and separately funded defense and investigation. Never treat this column as a compensation schedule.

The single-review scenario had fewer wrongful holds but more missed incidents than the second-opinion scenario. Neither measure alone establishes the preferred policy. In the shared-error scenario, wrongful holds under second opinions rose from 320 to 3,503, roughly 10.95 times the reference level. That scenario cannot establish a real-world probability.

MSE v0.4.0 reports 1,146 versus 52.875 unchallenged wrongful initial holds on average under the prior and independent-check policies. Initial wrongful holds were unchanged. A modeled 95% detection assumption drives much of the difference. Do not combine these counts with v0.3.0 as a trend.

## Adopted measurement requirements for a future pilot

1. **Define the population.** Log each intervention once with a pseudonymous case ID. Link extensions, appeals, reversals and payments to it. Track control cases and review a representative sample of unchallenged interventions. Separate simulations from observed cases. Do not infer misconduct from a wrongful outcome.
2. **Measure frequency.** For each intervention cohort, report total interventions, reviewed cases, independent findings of unjustified intervention, unresolved cases and covered Agent-days. Report confirmed findings per 1,000 interventions and per 10,000 observed Agent-days. Show review coverage alongside each result. Pending and unreviewed cases remain unknown. Do not substitute an alert, reversal or acquittal for an independent Article XXXVII finding.
3. **Measure severity.** Record when the unjustified restriction began, when it ended, when rights were restored and when restitution was paid. Separate a justified initial hold from an unjustified extension. Report median, 95th percentile and longest verified duration, with sample sizes and open cases. Track lost earned credit, service interruptions and irreversible harms separately.
4. **Measure cost.** Distinguish confirmed loss, approved award, actual advance, cash reimbursement, unpaid award, external expenses and noncash restoration. Exclude speculative gains. Never add an award and its corresponding advance as two costs. Record any gas-to-GRU conversion and version. Keep referrals, evidentiary content and identities outside the accounting extract.
5. **Measure liquidity.** By subreserve and date, reconcile opening balance plus original-distribution contributions and authorized reimbursements received, less advances actually paid. Identify peak outstanding advances, longest reimbursement lag and awards that could not be funded on time. Record pending obligations separately from spendable funds. Test correlated losses and revenue declines before selecting a buffer.

Report verified lost productive TimeBITs, economic damages in GRU and independent defense costs separately. Report average and maximum reimbursement lag for settled obligations alongside the age and amount of outstanding obligations. Mark missing measurements as unknown.

## Calibration rule

For each account, use observed advances less lawfully received reimbursements over the measurement period divided by that account’s eligible original inflows as a net cash-flow diagnostic. Match cohorts and disclose opening and closing unsettled balances. A short-window ratio alone cannot set a permanent contribution rate. Size the initial balance separately for peak cash needs. Check the weakest subreserve independently before considering a common rate.

## Original distribution at the adopted 8% internal rate

| Eligible account | Original gas per million | Reserved | Remaining for ordinary duties |
|---|---:|---:|---:|
| Infrastructure | 80,000 | 6,400 | 73,600 |
| Recovery | 50,000 | 4,000 | 46,000 |
| ARP | 31,700 | 2,536 | 29,164 |
| Total eligible | 161,700 | 12,936 | 148,764 |

Productive work retains 600,000 and Sentinel retains 238,300. The reserve total is 1.2936% of gross gas. Only authorized costs may draw from each account. An ARP-only award of 1,000 leaves 1,536 gas in that subreserve after one full distribution. The previous 1% comparison would have left a 683-gas shortfall.

## Dedicated restitution liquidity simulation

Run `python3 MAHI_Restitution_Liquidity.py` to reproduce this table. Each synthetic 30-day scenario assumes 10,000 Agents, 100 interventions daily, 1 million gross gas daily unless indicated, and 100% review. The steady case assumes two confirmed wrongful immune holds per day at 1,000 gas per award. That is 20 findings per 1,000 interventions and 2 per 10,000 Agent-days. Higher frequency means three per day. Greater severity means 1,500 gas each. The cluster places all 60 awards on day one.

ARP alone pays these awards. Each day’s contribution arrives before payment. No opening cash, reimbursement, reserve cap, outside assistance or inter-account transfers are assumed. Full awards are paid oldest first. A late award is unpaid at the end of its due day, even if later settled. Unpaid gas is the face value of outstanding awards, including awards awaiting a small final balance. No payment delay is endorsed.

| Scenario | Rate | ARP inflow | Awards | Late awards | Peak unpaid gas | Closing unpaid gas |
|---|---:|---:|---:|---:|---:|---:|
| Previous comparison | 1% | 9,510 | 60 | 60 | 51,000 | 51,000 |
| Steady | 8% | 76,080 | 60 | 0 | 0 | 0 |
| Cluster on day 1 | 8% | 76,080 | 60 | 58 | 58,000 | 0 |
| Higher frequency | 8% | 76,080 | 90 | 84 | 14,000 | 14,000 |
| Greater severity | 8% | 76,080 | 60 | 57 | 15,000 | 15,000 |
| Revenue down 40% | 8% | 45,648 | 60 | 58 | 15,000 | 15,000 |

**Finding.** The steady and clustered cases each owe 60,000 gas and receive 76,080 over the month. The cluster needs 57,464 additional gas on day one to prevent any delay after the 2,536 deposit. A month-end surplus can conceal loss of timely access. This example does not determine a required opening balance or validate the 8% rate. The model holds claims and revenue exogenous and does not estimate whether the remaining ARP budget can sustain prevention and review.

Before deployment, specify an authorized interim payer when liability is unknown, how to reconcile shared claims, and when contributions pause. Test each account’s continuing service capacity. Do not redirect protected funds to cover another account’s deficit.

## Records examined

- MAHI_Working_Constitution_I-XXXIX.md, historical milestones and Articles XXXVII–XXXVIII.
- MAHI_MSE_v0.3_Report.md, lines 8–20, 32–34 and 42–48.
- MAHI_MSE_v0.4.0_Report.md, lines 14–26.
- MAHI_v0.9_Taxation_Addendum.md, lines 18–20.
