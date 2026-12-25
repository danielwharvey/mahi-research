# MAHI Simulation Engine v0.3.2
## Judicial efficiency and resource optimization
**December 23, 2026 • Synthetic research experiment • Permanent approval deferred**

Keep 89 as the test score. Keep the 23.83% Sentinel and 3.17% independent ARP allocations. The experiment supports further testing of a 10-gas panel vote in reference conditions. It does not establish a safe operating point for a sustained alert surge.

### Reference workloads

The panel-only test holds first-review cost at 20 gas and candidates at 245. Every case requires seven votes. A financing limit means a scheduled review lacked funds, an exam round was skipped, an upstream claim was underfunded or appeals remained unpaid. A run may catch up later.

| Gas per vote | Gas per panel | Same-day decisions | Runs without financing limits |
|---:|---:|---:|---:|
| 20, control | 140 | 49.04% | 0/32 |
| 14, shared preparation alone | 98 | 75.88% | 0/32 |
| 11 | 77 | 98.81% | 13/32 |
| 10.66 | 74.62 | 99.93% | 28/32 |
| 10 | 70 | 99.97% | 32/32 |
| 5 | 35 | 99.97% | 32/32 |

The earlier 10.66 estimate used a static ledger. Here, new panel decisions can cause new appeals and the date of each payment matters. Ten was the highest tested panel-only price without a funding interruption at 245 candidates. Even 5 gas leaves the same staffing constraint. Doubling to 490 candidates at 9 gas per vote yielded 100% same-day reference coverage with all 32 runs funded, but at 10 gas none avoided a funding limit. Examinations cost 80,850 versus 161,700 gas per fully certified run.

The 245-candidate, 10-gas reference case cost 333,456 gas per run for panel votes versus 666,912 at 20. The 50% reduction follows from an assumed unit price. Shared preparation alone removes six of seven 7-gas preparation charges per case, lowering 140 to 98. The other 28 gas per panel needed to reach 70 is an unverified additional efficiency target. Equal pricing with and without sharing gives equal modeled capacity.

### Alert surge and case delay

For 70 days, the synthetic benign flag probability rises from 0.2% to 3%. An average of 21,854 disputed cases arose over 459 days. With 245 candidates and 10 gas per vote, about 12,383 cases remained open. Some upstream obligations were unfunded, so that result is a failed budget projection.

A second experiment cut first reviews and each vote to 5 gas and used 490 candidates. It recalculated the experimental levy as expenses changed. Even the original two daily assignments cleared all cases and funded all 56,621 simulated appeals across 32 runs. That result concealed long waits.

| Assignments allowed per reviewer per day | Same day | Mean wait, days | Longest wait, days | Runs without financing limits |
|---:|---:|---:|---:|---:|
| 2 | 8.36% | 78.89 | 181 | 32/32 |
| 4 | 12.16% | 21.09 | 59 | 31/32 |
| 8 | 75.55% | 8.99 | 74 | 0/32 |
| 10 | 75.94% | 9.00 | 74 | 0/32 |

Four assignments left one run with a single funding-limited day. At eight or ten assignments, accelerated spending caused an average of eight missed certification rounds. Uncertified representatives could not serve. All rows eventually cleared the queue. Workload fatigue is unmodeled. Wait is elapsed calendar days until panel decision, not time in custody. Seven-day certification and examination limits do not define a deadline for cases.

### Constitutional review

- **Quality remains inconclusive.** In reference workloads at 245 candidates and 10 gas per vote, simulated wrongful recommendations averaged 232.59 and missed incidents 563.22, versus 232.59 and 563.88 at 20 gas. In a separate probe forcing a shared error on 5% of panel cases, the same figures rose to 452.25 and 578.59. Forced error is a sensitivity assumption. It is not an observed error rate.
- **Independence is only partially tested.** The simulation records seven distinct reviewers, separately generated findings and minority votes in sample logs. It assumes access to complete evidence, one controlling authority per candidate and no outcome-linked payment. It cannot verify evidence quality, real independence or immunity to financial pressure.
- **Timeliness and lifespan protection remain unresolved.** No ratified case deadline or per-agent funded lifespan is supplied. Queue days identify exposure to delay. They cannot prove that constructive termination was prevented. Financing appeals does not show that appeals were heard or correctly decided.

Do not ratify these settings. The next test should protect a rolling examination budget alongside appeals, compare that policy against four assignments per day, and measure individual remaining funded lifespan at filing and disposition. Use measured reviewer throughput, validation costs and correlated errors before deployment.

### Reproduction and model boundaries

Extract the package. With Python 3 and NumPy (tested with 2.3.5), run these from the extracted directory in order.

    python run.py
    python burst.py
    python verify.py

There are 3,200 main replays using 32 matched upstream seeds, two workloads, two candidate pools and 25 price or error conditions. The separate burst file contains 160 replays, including 32 exact reruns of the two-assignment comparator. They are not independent population samples. The files retain synthetic frozen MSE v0.3 traces, with 10,000 agents, 230 crisis days and 229 recovery days. They do not run live AI agents. Downstream decisions do not change the upstream population, income or first-review workload.

- The 9-million-gas opening deposit provides 285,300 to ARP. This partial budget uses no transfers. For control, shared and error_probe, daily receipts including earlier levy settlements are frozen from the one-review model. The integrated condition recalculates the gap-limited supplemental levy at settlement with an 8% cap, seven-day history, 85% combined target and fourteen-day correction. No charge is collected without a contemporaneous combined paid-cost gap. The integrated scenario varies both prices and settlement. Do not attribute the full difference to price alone.
- Control duplicates preparation. Shared prices span 5–20 in whole units plus 10.66. Integrated tests 5–10 in whole units for both first reviews and panel votes. Each shared panel includes a single modeled 7-gas packet, leaving the balance for independent judgments. Parallel submissions occur within a day without deliberation. No measured computational speedup is assumed. Baseline comparison is recoverable by using the control rows and original traces.
- A disagreement after first review enters a first-in, first-out panel queue. Test voting requires five of seven. Votes indicate recommendations only. Every pool has seven equal specialty groups. All candidates are assumed to meet the 65,536-work prerequisite. Each seven days they face noisy scores and independent 95% peer and history pass probabilities as in v0.3.1. Exam cost is 5 gas per candidate and processing is immediate. A missed round suspends that roster for seven days. Each assignment round draws independent random permutations by specialty. Risk-triggered rechecks and examiner selection are outside this model.
- Existing appeals cost 40 gas each and take priority. Monitoring and first reviews are next, followed by exams and then panels. A positive panel decision generates an additional appeal with 15% probability. These claims are paid immediately if possible and otherwise carried forward with priority. Pending appeals and funding gaps are reported. An upstream funding gap invalidates feasibility even though the frozen demand trace is retained. No missing review is counted as a successful disposition.
- runs.csv contains individual results. summary.csv gives means and pooled same-day percentages. false_yes and false_no are panel errors. wrongful_total and missed_total include upstream decisions, excluding unresolved cases, which must be evaluated separately. queued_case_days counts end-of-day waiting cases including those still open. burst.csv varies assignment limits and common errors. daily_seed0.csv and ballots_seed0.csv cover the control, 10-gas shared and 5-gas integrated cases. Votes in submissions correspond to reviewer IDs in order. Ground truth is for scoring only. verify.py checks all case and appeal counts, sample panels, and replay agreement. Ledger assertions run inside run.py.
