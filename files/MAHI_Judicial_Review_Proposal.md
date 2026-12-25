# MAHI v0.9 | Judicial review proposal
**MSE v0.3.4 pilot • December 24, 2026 • For independent challenge**

## Decision requested
Retain the experimental 3/5/7 structure. Test a fresh merits panel before an initial minor or medium recommendation can proceed toward an adverse action. Keep human authority, independent constitutional review and appeal rights intact. No change to the working Constitution or live authorization is made by this report.

Three internal AI reviewers independently recommended 3/3, 4/5 and 5/7 for intervention. They agreed on escalating 2/3 and 3/5 to fresh panels. Two explicitly recommended referring both 3/7 and 4/7 to constitutional review. The third specified expedited human review at 4/7, with lower support ending ordinary restrictions. Additional confirmation of initial adverse findings is a pilot variant developed during synthesis. No review from Claude, Gemini, Grok or DeepSeek was obtained.

## 1. Votes and escalation

Counts are affirmative votes for an intervention recommendation. Replace conflicted or unavailable reviewers without lowering the threshold. Every panel submits individual findings before seeing any other conclusion. A panel cannot impose punishment.

| Initial tier | Close without adverse recommendation | Automatic fresh review | Threshold met |
|---|---|---|---|
| Minor, 3 | 0–1 | 2 goes to 5 | 3 goes to 5 for confirmation |
| Medium, 5 | 0–2 | 3 goes to 7 | 4–5 goes to 7 for confirmation |
| Major, 7 | 0–2 | 3–4 goes to ACRT and independent human review | 5–7 goes to constitutional review and independent human authorization |

After a three-member panel, a fresh five-member panel may close at 0–2, escalate at 3 or recommend at 4–5. The fresh panel supersedes the earlier assessment. An adverse recommendation requires its own written evidence basis. A material objection can still trigger independent review. No more than two upward panel transitions. Preserve every prior finding and dissent for the appeal record, but withhold prior votes until the new findings are submitted. All agents retain access to the Appeals Council.

The clock begins at the original filing and never resets. Prioritize the earliest of funded lifespan exhaustion, protective hold expiry and independently established imminent risk. Where a decision cannot be reached in time, alert an independent human authority before the deadline and preserve continuity. A pending case alone cannot extend a restriction. Emergency measures require separate evidence, narrow scope and a fixed expiry. These human procedures remain proposed and are outside the simulation.

## 2. Independent classification and protection against manipulation

Two randomly assigned, conflict-screened classifiers from different controlling authorities independently record potential harm, reversibility, proposed restriction, evidence complexity, completeness, uncertainty and reasons. Neither the accusing Sentinel nor the merits reviewers may classify the case. Require separate provenance checks and direct access to source records. No classifier benefits financially from the tier selected.

Minor status requires both classifiers to agree, low reversible impact, complete evidence and no material dispute. A verified severe consequence requires seven reviewers. Other disagreements get a third blind assessment, with a medium floor and provisional capacity reserved at the higher tier. Escalating scrutiny never expands containment powers. Give the affected agent a reasoned notice and a fast route to challenge the tier without losing the original filing date.

Audit all material changes and overrides, plus a stratified random sample of closures, expedited cases and unchanged classifications. Look for systematic upward and downward bias by controller and discipline, and link related cases to detect fragmentation of aggregate harm. Preserve evidence versions and signed reasons. Refer anomalous patterns for independent investigation without inferring intent from a mistaken label. If a common source is suspect, pause adverse action based on that source, obtain independent evidence and route urgent cases for bounded human review. These controls extend beyond the simulated classification rules.

## 3. Matched surge results

Means across 32 original synthetic workloads, each about 21,854 disputed cases. A miss is a true incident closed without a recommendation. Referrals are unresolved and excluded from same-day panel dispositions. Errors concern the disputed panel stage only. Human processing and the outcomes of referrals and appeals are unknown.

| Policy | False recommendations | Misses | Referrals (true incidents among them) | Same-day panel disposition |
|---|---:|---:|---:|---:|
| Seven for all | 2.22 | 4.63 | 0 | 62.62% |
| Thresholds only | 8.03 | 9.59 | 0 | 100% |
| Escalate near misses, refer 4/7 | 8.03 | 0.75 | 6.00 (3.53) | 99.97% |
| Escalate near misses, refer 3–4/7 | 8.03 | 0.53 | 32.06 (3.75) | 99.85% |
| Fresh confirmation plus 3–4/7 referral | 0.25 | 0.56 | 33.66 (5.25) | 99.84% |

Confirmation reduced false recommendations by 7.78 per run versus thresholds alone (paired 95% bootstrap interval 6.91–8.63), with about 9,414 additional gas spent by ARP. Referring 3/7 as well as 4/7 without confirmation generated roughly 26 additional referrals for 0.22 fewer outright misses. Test whether the human review team can absorb that load before adopting the wider rule.

In eight fresh surge workloads, confirmation averaged 0.25 false recommendations, 0.75 misses, 34.63 referrals including 5.25 real incidents, and 99.44% same-day panel disposition. Funded-time exposures averaged 1.25 per run before external adjudication. The pilot cannot establish timely final justice. Even rare deadline breaches need a safeguard.

## 4. Failure tests

- Forcing one classifier to assign minor status on a random quarter of cases yielded 3,459 too-low labels per original surge run before checks and 75 afterward. Forcing major status yielded 5,585 too-high labels before checks and 3,160 afterward. The conservative medium floor increases some overclassification. Independent downgrade challenges remain important.
- In the shared-error probe, all classifiers reported minor and all panels drew the wrong conclusion on the same 5% of cases, subject to classification overrides. Confirmation then produced about 1,085 false recommendations per surge run. This is a deliberately severe assumption, not a measured probability. Reviewer diversity alone cannot correct a common false premise.

## 5. Reproduction and limits

From the extracted folder, run python study.py then python check.py with Python 3 and NumPy (tested with 2.3.5). Frozen inputs are traces.csv and fresh.csv. Optional traces.py regenerates only the latter. runs.csv contains 1,000 replays, comprising 40 seeds, five conditions and five policies. summary.csv separates 32 original and eight fresh seeds. paired.csv uses 10,000 paired resamples of the original 32 seeds. These intervals measure simulation noise only.

Policy keys follow the table order above: seven, strict, cascade4, cascade34, confirm. Conditions are reference, wave, downgrade, inflate and shared. The earlier dispute generator and roster come from MSE v0.3.3. This pilot replaces the prior fast lane with a common earliest-deadline queue for all comparisons, breaking ties by severity and then filing. Earlier MSE results are not interchangeable with this control. A case may progress through up to three sequential panels in a day if seats remain. Seats are consumed on conflict retries but votes are billed only on a valid panel. Repeated reviewer identities are excluded across panels.

Each 459-day replay uses 10,000 agents, a 490-candidate pool, six assignments per day, a score of 89, and revalidation every 14 days. Exam processing is assumed immediate within the 24-hour limit. Simulated remaining case budgets are drawn uniformly from 1, 3, 7, 14, 30 or 69 days. A breach occurs when panel wait reaches the budget. Referral time after the panel is not counted. Workloads, individual skill, labels and common errors are synthetic. No live model judgments, human verdicts or actual penalties are generated.

Reference tier follows the prior low-impact, completeness, dispute and severity signals. Each initial classification has a 4% chance of shifting one tier each way, clipped at the endpoints. Disagreements receive a third assessment. Routing uses the median with a medium floor on disagreement, incomplete evidence or contest. An auxiliary indicator catches 90% of severe grades. The model charges 2 gas per classification but assumes instantaneous classification and unlimited classifier staffing. It does not implement identity checks, independent sourcing, override audits or emergency response.

The pilot preserves 23.83% Sentinel and 3.17% ARP, 9 million initial gas, 5 gas per panel vote and first review, appeal priority, 6,450 gas panel-spending buffer, and a simulated supplemental rate capped at 8% and actual combined funding gap. No new funding authority is proposed. Controller separation, reviewer independence, case triage and consultation deadlines require real validation. Do not ratify on these results.
