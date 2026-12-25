# MAHI MSE v0.3.3
## Judicial congestion and protection against constructive termination
**December 24, 2026 · Experimental triage specification and results**

Use three independent reviewers for minor cases, five for medium and seven for major in the experimental model. Preserve 14-day certification, 24-hour qualification processing, independent submissions, dissent and appeals. Keep seven-member comparison runs. No change to permanent constitutional provisions or live enforcement has been made.

**Finding.** Smaller panels relieved congestion at the cost of more incorrect recommendations. None of the tested voting rules established that the smaller panels preserve the quality of seven-member review. Treat the tiered design as an experiment pending independent validation.

### Scope and triage

| Tier | Intake rule tested | Reviewers | Votes to recommend intervention, test A / B | Panel gas |
|---|---|---:|---|---:|
| Minor | Low impact, complete, uncontested, no severe indicator | 3 | 2 / 3 | 15 |
| Medium | Remaining cases, including incomplete or contested minor claims | 5 | 3 / 4 | 25 |
| Major | Severe indicator overrides other signals | 7 | 5 / 5 | 35 |

Each dispute gets a new selection. The simulation assigns a tier before queueing. The scheduler cannot read the true incident label. Triage is fallible. On average 6.5 real incidents per surge run entered the minor lane. A real system needs an accessible way to contest classification, reopen a case on new evidence and escalate serious consequences to full review. No binding sanctions are modeled.

### Matched surge results

Each row summarizes 32 replays of 459 days. Counts are mean events per replay. Deadline exposure is the percentage of cases whose wait reached their assigned remaining funded time. Errors count only disputed panel-stage decisions. A false intervention means recommending action against a benign case. A miss means declining intervention on a true incident.

| Policy | Mean wait in days | Deadline exposure | False interventions | Misses |
|---|---:|---:|---:|---:|
| Arrival order, seven agents, four assignments | 20.663 | 57.224% | 1.53 | 5.41 |
| Triage, seven agents, six assignments | 9.438 | 5.484% | 1.34 | 5.69 |
| Tiered A, fast lane, four assignments | 0.751 | 0% | 249.59 | 4.78 |
| Tiered A, fast lane, six assignments | 0 | 0% | 250.16 | 4.81 |
| Tiered B, fast lane, six assignments | 0 | 0% | 8.13 | 10.56 |

The last two rows cover the same 699,319 disputed cases across 32 synthetic worlds. All were handled on the filing day, with no missed exam rounds or unpaid closing appeals. The two voting rules produce different judgments on the same workload. Tiered panel cost averaged 470,207 gas versus 764,880 for seven reviewers, down 38.53%. This is panel spending only.

Under reference demand every policy met every modeled time budget. Error differences persisted. Average false recommendations were 0.28 under seven-member triage, 52.03 under rule A and 2.31 under rule B at six assignments. Stricter voting did not restore the reference error profile.

### What the fast lane changes

With four assignments and rule A, adding the fast lane raised same-day minor service from 87.86% to 99.10%. Same-day medium service fell from 87.81% to 85.63%. The longest medium wait rose from 36 to 47 days. Major service stayed at 99.98%. At six assignments the tiered panels completed all cases on arrival with or without the fast lane. The extra capacity and smaller panels explain that result. Consider reserving fast slots only during congestion and testing a maximum wait for medium cases.

### Lifespan and due process

Remaining time at filing is a synthetic, equally likely draw of 1, 3, 7, 14, 30 or 69 days, matched across policies. A wait equal to the budget already counts as a breach. The unit is a case, not a unique agent. Multiple cases may pertain to the same person or agent in a live system. No actual lifespans or restrictions were observed. The assumed distribution, especially the frequency of long-lived cases, affects exposure.

A separate hypothetical calculation caps restriction duration at the smaller of observed wait and remaining time minus one day. It leaves the underlying case open. With one day left that would prohibit an automatic hold. Its one-day margin is built into the formula. It is neither evidence of safety nor a release authorization. The raw breach metric never uses that cap. Time to appeal adjudication, actual detention, resource burn, downstream enforcement, human escalation and the consequences of lifting a hold remain unmodeled. An appeal payment is not proof of a timely, fair hearing.

### Reproduction

Extract the archive and run the following in its directory with Python 3 and NumPy (tested with 2.3.5).

    python mse033.py
    python verify.py

The code uses local synthetic traces. There are 8 policies × 2 conditions × 32 seeds = 512 replays. The 64 arrival-order controls reproduce the 14-day comparator's cases, closing ARP balance, exam costs, levy, dispositions and queue days. The report uses pooled exposure rates and average counts. Sampling intervals in paired.csv resample the 32 seeds 10,000 times. They exclude model uncertainty.

- Frozen traces for 10,000 agents cover 230 crisis days and 229 recovery days. The surge increases false flags to 3% on days 81–150. Disputes arise after independent first review rejects a Sentinel flag. No real incidents, autonomous enforcement or actual tax collection are involved.
- Synthetic severe indicators occur for 75% of true incidents and 7.5% of benign disputes. Low-impact signals occur for 10% and 60% respectively. Completeness is 90% and contested status 12%. These are independent draws conditional on the incident class. Criteria and signal accuracy require calibration. No reclassification is modeled after intake.
- 490 candidates span seven disciplines. Each has a distinct controller by assumption. Qualifying experience is assumed. The test score is 89 with peer and history checks. Each 14-day round costs 2,450 gas, 80,850 across 33 rounds. A failed round suspends service. The model assumes instantaneous checks and static skill, with no early requalification triggers.
- Every assignment round randomly permutes eligible agents within disciplines. Consecutive seats rotate through the seven fields, so no panel repeats a reviewer or a field. The model does not require specific specialties on smaller panels. Correct-vote probability is 0.90 plus 0.009 per latent skill point above 91, bounded to 0.60–0.99. Votes are separate draws conditioned on the case. This assumes no correlated errors or fatigue. The sample audit preserves all initial votes.
- FIFO4 is the prior four-assignment arrival-order control. split6 uses deadline priority with an overdue share. In triage tests, reserve about 20% of available seats for overdue work, then serve cases on their final funded day, then allocate up to 20% of seats for major and up to 30% for minor cases. Remaining slots follow earliest deadline. Earlier priorities can consume the daily budget. Only complete panels can start. Unused capacity returns to general review. tier_plain omits the minor reservation. tier_seven6 applies the queue with seven reviewers for all tiers. tier_fast and tier_strict use rules A and B respectively. The suffix gives the maximum daily assignments per reviewer.
- From the 9 million gas deposit, Sentinel starts with 2,144,700 and ARP with 285,300. They retain 23.83% and 3.17% of ordinary revenue independently. Existing appeals cost 40 gas and receive priority. First reviews and panel votes cost 5 gas each. Additional appeals arise on 15% of positive recommendations. Comparison policies except FIFO4 hold back 6,450 gas from panel spending for a renewal and 100 appeals. This is a planning buffer, not a guaranteed floor after urgent expenses. The experimental supplement uses the preceding seven days and 14-day correction, capped at 8% of revenue and current combined paid-cost gap. Income, future incident arrivals and upstream decisions do not respond to panel outcomes.
- summary.csv and tiers.csv show aggregate and surge breakdowns. runs.csv, cohorts.csv, by_budget.csv and paired.csv support sensitivity analysis. cases_seed0.csv records tier, panel size, reviewers, submissions and time budgets for surge seed zero. previous.csv is the frozen weekly-study comparator filtered to 14 days. traces.csv supplies the upstream workload. The old FIFO4 option is available for rollback comparisons.

**Decision boundary.** The existing constitutional prohibition on reducing panel size solely for cost remains in force. This test assigns panel sizes by case severity. The higher error counts warrant further safeguards before adoption. A useful next comparison would require corroborating evidence or an independent escalation before a disputed minor or medium recommendation can restrict an agent.
